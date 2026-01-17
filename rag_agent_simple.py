"""
RAG-based HS-Code Classification Agent with Agentic Validation (Simplified)
"""

import os
import time
import json
import requests
import re
from typing import Dict, List, Tuple
from vector_store import HSCodeVectorStore


class ClassificationResult:
    """Result model for classification"""
    def __init__(self):
        self.hs_code = "UNABLE_TO_CLASSIFY"
        self.category = "Unknown"
        self.confidence = 0.0
        self.reasoning = ""
        self.requires_manual_review = True
        self.alternative_codes = []


class HSCodeAgent:
    def __init__(
        self,
        vector_store: HSCodeVectorStore,
        confidence_threshold: float = 0.80,
        api_key: str = None
    ):
        """
        Initialize HS-Code classification agent
        
        Args:
            vector_store: Initialized vector store for RAG
            confidence_threshold: Minimum confidence to auto-classify
            api_key: Google API key
        """
        self.vector_store = vector_store
        self.confidence_threshold = confidence_threshold
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY not set in environment")
        
        self.gemini_url = "https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent"
    
    def _call_gemini(self, prompt: str) -> str:
        """Call Gemini API with optimized parameters for classification"""
        headers = {"Content-Type": "application/json"}
        data = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.2,  # Lower for more deterministic classification
                "maxOutputTokens": 1024,
                "topP": 0.9,
                "topK": 40
            }
        }
        
        try:
            response = requests.post(
                f"{self.gemini_url}?key={self.api_key}",
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if "candidates" in result and result["candidates"]:
                    return result["candidates"][0]["content"]["parts"][0]["text"]
            else:
                print(f"API Error: {response.status_code}")
                print(response.text)
                
        except Exception as e:
            print(f"API call failed: {e}")
        
        return ""
    
    def classify(self, product_description: str) -> Tuple[ClassificationResult, float]:
        """
        Classify a product and suggest HS code
        
        Args:
            product_description: Description of the product to classify
            
        Returns:
            Tuple of (ClassificationResult, processing_time_ms)
        """
        start_time = time.time()
        result = ClassificationResult()
        
        try:
            # Step 1: Retrieve relevant context from vector store
            retrieved_docs = self.vector_store.search(product_description, top_k=3)
            
            # Format context for LLM
            context_text = self._format_context(retrieved_docs)
            
            # Step 2: Call Gemini API with RAG context
            prompt = self._create_prompt(product_description, context_text)
            response = self._call_gemini(prompt)
            
            # Step 3: Parse response
            result = self._parse_response(response, product_description, retrieved_docs)
            
            # Step 4: Apply validation logic
            if result.confidence < self.confidence_threshold:
                result.requires_manual_review = True
        
        except Exception as e:
            result.reasoning = f"Error during classification: {str(e)}"
            result.requires_manual_review = True
        
        processing_time = (time.time() - start_time) * 1000  # Convert to ms
        
        return result, processing_time
    
    def _create_prompt(self, product_description: str, context_text: str) -> str:
        """Create an enhanced classification prompt with better guidance"""
        return f"""You are an expert HS-Code (Harmonized System) classifier with deep knowledge of trade logistics.

TASK: Classify the following product according to the HS-Code system.

PRODUCT TO CLASSIFY:
{product_description}

REFERENCE EXAMPLES FROM KNOWLEDGE BASE:
{context_text}

CLASSIFICATION INSTRUCTIONS:
1. Analyze the product's PRIMARY material composition and function
2. Compare it to the reference examples provided - these are real similar products
3. Consider specific HS-Code rules:
   - Coffee: 0901 series (distinguish roasted vs. green)
   - Electronics: 8542 for processors/chips, 8541 for semiconductors, 8507 for batteries
   - Textiles: 5208 for cotton fabric, 6204/6209 for clothing
   - Polymers: 3901 for polyethylene, 3902 for others
   - Machinery: 8501 for motors, 8419 for machines
   - Renewables: 8541.43 for solar panels
4. Increase confidence if you find matching material or function in references
5. Flag as AMBIGUOUS if the product could reasonably fit multiple categories

YOUR RESPONSE (mandatory format - extract exact fields):
HS_CODE: [8-digit code or UNABLE_TO_CLASSIFY]
CONFIDENCE: [0-100]
REASONING: [2-3 sentences explaining your choice]
ALTERNATIVES: [other plausible codes if any, or "NONE"]
AMBIGUITY_FLAG: [YES if uncertain, NO otherwise]

CRITICAL: Be precise with 8-digit codes. Only return numeric codes matching the reference format."""
    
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
        """Parse LLM response into structured result with better error handling"""
        
        result = ClassificationResult()
        
        if not response:
            result.reasoning = "No response received from API"
            result.requires_manual_review = True
            return result
        
        try:
            lines = response.split('\n')
            parsed = {}
            
            # Extract key-value pairs with robust parsing
            for line in lines:
                if ':' in line:
                    key, value = line.split(':', 1)
                    key_clean = key.strip().upper()
                    value_clean = value.strip()
                    parsed[key_clean] = value_clean
            
            # Extract and validate HS_CODE
            if "HS_CODE" in parsed:
                code = parsed["HS_CODE"].strip()
                # Validate format: should be 8 digits
                if code == "UNABLE_TO_CLASSIFY":
                    result.hs_code = "UNABLE_TO_CLASSIFY"
                    result.requires_manual_review = True
                elif code.replace('.', '').isdigit() or (len(code) == 8 and code.isdigit()):
                    result.hs_code = code
                else:
                    # Try to extract 8-digit code from the response
                    match = re.search(r'\d{4}\.\d{2}\.\d{2}|\d{8}', response)
                    if match:
                        result.hs_code = match.group()
                    else:
                        result.hs_code = "UNABLE_TO_CLASSIFY"
                        result.requires_manual_review = True
            
            # Extract and validate CONFIDENCE
            if "CONFIDENCE" in parsed:
                try:
                    confidence_str = parsed["CONFIDENCE"].replace('%', '').replace('-', '').strip()
                    # Try to extract just the number
                    num_match = re.search(r'\d+', confidence_str)
                    if num_match:
                        confidence_val = float(num_match.group())
                        result.confidence = min(100, max(0, confidence_val)) / 100.0
                    else:
                        result.confidence = 0.5
                except:
                    result.confidence = 0.5
            
            # Extract REASONING
            if "REASONING" in parsed:
                result.reasoning = parsed["REASONING"][:500]  # Limit length
            
            # Check for AMBIGUITY_FLAG
            if "AMBIGUITY_FLAG" in parsed:
                flag_value = parsed["AMBIGUITY_FLAG"].upper()
                if "YES" in flag_value or "AMBIGUOUS" in flag_value or "UNCLEAR" in flag_value:
                    result.requires_manual_review = True
            
            # Extract ALTERNATIVES
            if "ALTERNATIVES" in parsed:
                alts = parsed["ALTERNATIVES"]
                if alts.upper() not in ["NONE", "N/A"] and alts.strip():
                    alt_codes = [c.strip() for c in alts.split(',') if c.strip()]
                    result.alternative_codes = [{"code": code} for code in alt_codes]
            
            # Infer category and boost confidence if we have exact match in KB
            if result.hs_code != "UNABLE_TO_CLASSIFY" and retrieved_docs:
                for doc in retrieved_docs:
                    if doc["metadata"].get("hs_code") == result.hs_code:
                        result.category = doc["metadata"].get("category", "Unknown")
                        # Boost confidence if we found exact match
                        result.confidence = min(1.0, result.confidence + 0.15)
                        break
        
        except Exception as e:
            result.reasoning = f"Error parsing response: {str(e)}"
            result.requires_manual_review = True
        
        return result


def create_agent(vector_store: HSCodeVectorStore, confidence_threshold: float = 0.80) -> HSCodeAgent:
    """Factory function to create classification agent"""
    return HSCodeAgent(vector_store, confidence_threshold)
