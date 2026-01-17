"""
RAG-based HS-Code Classification Agent with Agentic Validation
"""

import os
import time
from typing import Dict, List, Tuple
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from vector_store import HSCodeVectorStore
from pydantic import BaseModel


class ClassificationResult(BaseModel):
    """Result model for classification"""
    hs_code: str
    category: str
    confidence: float
    reasoning: str
    requires_manual_review: bool
    alternative_codes: List[Dict] = []


class HSCodeAgent:
    def __init__(
        self,
        vector_store: HSCodeVectorStore,
        confidence_threshold: float = 0.80,
        model_name: str = "gemini-pro"
    ):
        """
        Initialize HS-Code classification agent
        
        Args:
            vector_store: Initialized vector store for RAG
            confidence_threshold: Minimum confidence to auto-classify
            model_name: Google Gemini model to use
        """
        self.vector_store = vector_store
        self.confidence_threshold = confidence_threshold
        self.llm = ChatGoogleGenerativeAI(
            model=model_name,
            temperature=0.3,  # Lower temperature for more consistent classification
            max_output_tokens=1024
        )
        
        self.classification_prompt = PromptTemplate(
            input_variables=["product_description", "retrieved_context"],
            template="""You are an expert in trade logistics and HS-Code (Harmonized System codes) classification.

Product Description: {product_description}

Retrieved Context from Knowledge Base:
{retrieved_context}

Based on the product description and the knowledge base context, provide:
1. The most likely HS code
2. Your confidence level (0-100)
3. Brief reasoning for your choice
4. Any alternative codes that could apply

Format your response as:
HS_CODE: [code]
CONFIDENCE: [0-100]
REASONING: [explanation]
ALTERNATIVES: [comma-separated list of alternatives or "NONE"]
AMBIGUITY_FLAG: [YES/NO - if multiple codes could reasonably apply]

If you cannot confidently assign a code, return "UNABLE_TO_CLASSIFY" and explain why."""
        )
        
        self.chain = LLMChain(llm=self.llm, prompt=self.classification_prompt)
    
    def classify(self, product_description: str) -> Tuple[ClassificationResult, float]:
        """
        Classify a product and suggest HS code
        
        Args:
            product_description: Description of the product to classify
            
        Returns:
            Tuple of (ClassificationResult, processing_time_ms)
        """
        start_time = time.time()
        
        # Step 1: Retrieve relevant context from vector store
        retrieved_docs = self.vector_store.search(product_description, top_k=3)
        
        # Format context for LLM
        context_text = self._format_context(retrieved_docs)
        
        # Step 2: Call LLM with RAG context
        response = self.chain.run(
            product_description=product_description,
            retrieved_context=context_text
        )
        
        # Step 3: Parse response
        result = self._parse_response(response, product_description, retrieved_docs)
        
        # Step 4: Apply validation logic
        if result.confidence < self.confidence_threshold:
            result.requires_manual_review = True
        
        processing_time = (time.time() - start_time) * 1000  # Convert to ms
        
        return result, processing_time
    
    def _format_context(self, retrieved_docs: List[Dict]) -> str:
        """Format retrieved documents for LLM prompt"""
        if not retrieved_docs:
            return "No similar products found in knowledge base."
        
        context_parts = []
        for i, doc in enumerate(retrieved_docs, 1):
            metadata = doc.get("metadata", {})
            similarity = doc.get("similarity", 0)
            context_parts.append(
                f"Match {i} (Relevance: {similarity:.1%}):\n"
                f"  Description: {metadata.get('description', 'N/A')}\n"
                f"  HS Code: {metadata.get('hs_code', 'N/A')}\n"
                f"  Category: {metadata.get('category', 'N/A')}"
            )
        
        return "\n".join(context_parts)
    
    def _parse_response(
        self,
        response: str,
        product_description: str,
        retrieved_docs: List[Dict]
    ) -> ClassificationResult:
        """Parse LLM response into structured result"""
        
        result = ClassificationResult(
            hs_code="UNABLE_TO_CLASSIFY",
            category="Unknown",
            confidence=0.0,
            reasoning="Failed to parse LLM response",
            requires_manual_review=True
        )
        
        try:
            lines = response.split('\n')
            parsed = {}
            
            for line in lines:
                if ':' in line:
                    key, value = line.split(':', 1)
                    parsed[key.strip()] = value.strip()
            
            # Extract fields
            if "HS_CODE" in parsed:
                result.hs_code = parsed["HS_CODE"]
            
            if "CONFIDENCE" in parsed:
                try:
                    confidence_str = parsed["CONFIDENCE"].replace('%', '').strip()
                    result.confidence = float(confidence_str) / 100.0
                except:
                    result.confidence = 0.5
            
            if "REASONING" in parsed:
                result.reasoning = parsed["REASONING"]
            
            # Check for ambiguity flag
            if "AMBIGUITY_FLAG" in parsed:
                if "YES" in parsed["AMBIGUITY_FLAG"].upper():
                    result.requires_manual_review = True
            
            # Extract alternatives
            if "ALTERNATIVES" in parsed:
                alts = parsed["ALTERNATIVES"]
                if alts.upper() != "NONE" and alts.strip():
                    result.alternative_codes = [
                        {"code": code.strip()} for code in alts.split(',')
                    ]
            
            # Infer category from retrieved docs if available
            if retrieved_docs and result.hs_code != "UNABLE_TO_CLASSIFY":
                for doc in retrieved_docs:
                    if doc["metadata"].get("hs_code") == result.hs_code:
                        result.category = doc["metadata"].get("category", "Unknown")
                        break
        
        except Exception as e:
            result.reasoning = f"Error parsing response: {str(e)}"
            result.requires_manual_review = True
        
        return result


def create_agent(vector_store: HSCodeVectorStore, confidence_threshold: float = 0.80) -> HSCodeAgent:
    """Factory function to create classification agent"""
    return HSCodeAgent(vector_store, confidence_threshold)
