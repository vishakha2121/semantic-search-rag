import google.generativeai as genai
from typing import List
from app.config import config

class RAGService:
    def __init__(self):
        genai.configure(api_key=config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-pro')
    
    def generate_answer(self, query: str, context: str) -> str:
        """Generate answer using Gemini API"""
        prompt = f"""You are a helpful assistant. Answer the question based on the provided context.

Context:
{context}

Question: {query}

Answer concisely and accurately. If the answer is not in the context, say "I don't have enough information to answer this question."
"""
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating answer: {str(e)}"

# Singleton instance
rag_service = RAGService()