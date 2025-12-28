import asyncio
from typing import List, Dict, Any
from uuid import UUID
from langdetect import detect

from sqlalchemy.orm import Session
from qdrant_client import QdrantClient
from qdrant_client.http import models
from openai import OpenAI

from src.models.database import QueryLog
from src.models.schemas import QueryLogCreate


class QueryService:
    def __init__(self, db: Session, qdrant_client: QdrantClient, openai_client: OpenAI):
        self.db = db
        self.qdrant_client = qdrant_client
        self.openai_client = openai_client

    def detect_language(self, text: str) -> str:
        """Detect the language of the input text."""
        try:
            detected_lang = detect(text)
            return detected_lang
        except:
            # Default to English if detection fails
            return "en"

    def search_similar_chunks(self, query: str, book_id: UUID, top_k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar text chunks in Qdrant."""
        collection_name = f"book_{book_id}"
        
        query_embedding = self.generate_embedding(query)
        
        search_result = self.qdrant_client.search(
            collection_name=collection_name,
            query_vector=query_embedding,
            limit=top_k,
            with_payload=True
        )
        
        results = []
        for hit in search_result:
            results.append({
                "chunk_id": hit.id,
                "text": hit.payload.get("chunk_text", ""),
                "similarity": hit.score
            })
        
        return results

    def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for the given text using OpenAI API."""
        response = self.openai_client.embeddings.create(
            input=text,
            model="text-embedding-ada-002"
        )
        return response.data[0].embedding

    def generate_answer(self, query: str, context: str, language: str) -> str:
        """Generate an answer based on the query and context using OpenAI API."""
        prompt = f"""
        You are a helpful assistant that answers questions based only on the provided context.
        Do not use any external knowledge or make up information.
        If the answer is not available in the context, explicitly state that the information is not available.
        
        Context: {context}
        
        Question: {query}
        
        Answer in {language}:
        """
        
        response = self.openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.3
        )
        
        return response.choices[0].message.content.strip()

    def query_book(self, query: str, book_id: UUID, user_id: UUID = None) -> Dict[str, Any]:
        """Process a query against a specific book."""
        import time
        start_time = time.time()
        
        # Detect language of the query
        query_language = self.detect_language(query)
        
        # Search for relevant chunks
        relevant_chunks = self.search_similar_chunks(query, book_id)
        
        # Combine the context from relevant chunks
        context = " ".join([chunk["text"] for chunk in relevant_chunks])
        
        # Generate the answer
        answer = self.generate_answer(query, context, query_language)
        
        # Calculate response time
        response_time = int((time.time() - start_time) * 1000)
        
        # Log the query
        query_log = QueryLogCreate(
            query_text=query,
            query_language=query_language,
            response_text=answer,
            book_content_id=book_id,
            query_type="GENERAL",
            response_time_ms=response_time,
            user_id=user_id
        )
        
        query_log_db = QueryLog(**query_log.model_dump())
        self.db.add(query_log_db)
        self.db.commit()
        
        return {
            "query_id": query_log_db.id,
            "answer": answer,
            "sources": relevant_chunks,
            "language": query_language,
            "processing_time_ms": response_time
        }

    def query_with_selection(self, query: str, selected_text: str, book_id: UUID, user_id: UUID = None) -> Dict[str, Any]:
        """Process a query against selected text only."""
        import time
        start_time = time.time()
        
        # Detect language of the query
        query_language = self.detect_language(query)
        
        # Generate the answer based only on selected text
        answer = self.generate_answer(query, selected_text, query_language)
        
        # Calculate response time
        response_time = int((time.time() - start_time) * 1000)
        
        # Log the query
        query_log = QueryLogCreate(
            query_text=query,
            query_language=query_language,
            response_text=answer,
            book_content_id=book_id,
            query_type="SELECTION",
            response_time_ms=response_time,
            selected_text=selected_text,
            user_id=user_id
        )
        
        query_log_db = QueryLog(**query_log.model_dump())
        self.db.add(query_log_db)
        self.db.commit()
        
        return {
            "query_id": query_log_db.id,
            "answer": answer,
            "selected_text_used": selected_text,
            "language": query_language,
            "processing_time_ms": response_time
        }