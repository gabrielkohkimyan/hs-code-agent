"""
Vector store and embeddings management using in-memory implementation
"""

import requests
import json
from knowledge_base import HISTORICAL_KNOWLEDGE_BASE
import os
from typing import List, Dict, Tuple


class SimpleTextSimilarity:
    """Enhanced text similarity using keyword matching and semantic weighting"""
    
    # High-value keywords for specific categories
    KEYWORD_WEIGHTS = {
        # Coffee/Tea
        'coffee': 1.5, 'roasted': 1.3, 'robusta': 1.4, 'arabica': 1.4, 'bean': 1.2,
        'tea': 1.5, 'green': 1.2, 'fermented': 1.1,
        # Electronics/Computing
        'processor': 1.6, 'gpu': 1.5, 'circuit': 1.4, 'chip': 1.4, 'electronic': 1.2,
        'laptop': 1.5, 'computer': 1.4, 'battery': 1.3, 'rechargeable': 1.2,
        # Textiles
        'cotton': 1.5, 'fabric': 1.3, 'textile': 1.3, 'woven': 1.2, 'clothing': 1.2, 'shirt': 1.1,
        # Chemicals/Polymers
        'polyethylene': 1.6, 'polymer': 1.5, 'plastic': 1.4, 'resin': 1.3, 'ethylene': 1.4,
        # Machinery/Motor
        'motor': 1.5, 'electric': 1.3, 'mechanical': 1.2,
        # Medical/Solar
        'sterilizer': 1.6, 'medical': 1.4, 'solar': 1.6, 'photovoltaic': 1.5, 'cell': 1.2,
        # Modifiers
        'portable': 1.2, 'rechargeable': 1.2, 'industrial': 1.1, 'premium': 1.0, 'high-performance': 1.1
    }
    
    # Stop words to ignore
    STOP_WORDS = {'a', 'an', 'the', 'and', 'or', 'but', 'in', 'of', 'to', 'for', 'with', 'by', 'is', 'are', 'as'}
    
    @staticmethod
    def extract_keywords(text: str) -> Dict[str, float]:
        """Extract keywords with weights"""
        text_lower = text.lower()
        # Simple keyword extraction - keep words that aren't stop words
        words = text_lower.split()
        keywords = {}
        
        for word in words:
            # Clean punctuation
            clean_word = ''.join(c for c in word if c.isalnum())
            
            if clean_word and len(clean_word) > 2 and clean_word not in SimpleTextSimilarity.STOP_WORDS:
                weight = SimpleTextSimilarity.KEYWORD_WEIGHTS.get(clean_word, 1.0)
                keywords[clean_word] = keywords.get(clean_word, 0) + weight
        
        return keywords
    
    @staticmethod
    def similarity_score(text1: str, text2: str) -> float:
        """Calculate weighted text similarity"""
        keywords1 = SimpleTextSimilarity.extract_keywords(text1)
        keywords2 = SimpleTextSimilarity.extract_keywords(text2)
        
        if not keywords1 or not keywords2:
            return 0.0
        
        # Weighted Jaccard similarity
        all_keywords = set(keywords1.keys()) | set(keywords2.keys())
        intersection_score = sum(
            min(keywords1.get(k, 0), keywords2.get(k, 0)) 
            for k in all_keywords
        )
        union_score = sum(
            max(keywords1.get(k, 0), keywords2.get(k, 0)) 
            for k in all_keywords
        )
        
        return intersection_score / union_score if union_score > 0 else 0.0


class HSCodeVectorStore:
    def __init__(self, collection_name: str = "hs_codes"):
        """Initialize in-memory vector store"""
        self.collection_name = collection_name
        self.documents = []
        self.metadata_list = []
        
    def build_knowledge_base(self):
        """Ingest historical knowledge base into vector store"""
        # Prepare documents
        for idx, item in enumerate(HISTORICAL_KNOWLEDGE_BASE):
            # Create rich document with all available information
            doc_text = f"{item['description']} {item['category']} {item['details']}"
            
            self.documents.append(doc_text)
            self.metadata_list.append({
                "hs_code": item["hs_code"],
                "category": item["category"],
                "description": item["description"]
            })
        
        print(f"[OK] Ingested {len(self.documents)} documents into vector store")
        return self
    
    def search(self, query: str, top_k: int = 3) -> list:
        """
        Retrieve top-k most relevant documents from vector store
        
        Args:
            query: Product description to search for
            top_k: Number of results to return
            
        Returns:
            List of (document, metadata, similarity) tuples
        """
        if not self.documents:
            raise ValueError("Vector store not initialized. Call build_knowledge_base() first.")
        
        # Calculate similarity scores using simple text matching
        similarities = []
        for doc in self.documents:
            similarity = SimpleTextSimilarity.similarity_score(query, doc)
            similarities.append(similarity)
        
        # Get top-k indices
        indexed_similarities = list(enumerate(similarities))
        top_indices = sorted(indexed_similarities, key=lambda x: x[1], reverse=True)[:top_k]
        
        # Parse results
        retrieved = []
        for idx, sim_score in top_indices:
            retrieved.append({
                "document": self.documents[idx],
                "metadata": self.metadata_list[idx],
                "similarity": float(sim_score)
            })
        
        return retrieved


def initialize_vector_store() -> HSCodeVectorStore:
    """Factory function to initialize and build vector store"""
    store = HSCodeVectorStore()
    store.build_knowledge_base()
    return store
