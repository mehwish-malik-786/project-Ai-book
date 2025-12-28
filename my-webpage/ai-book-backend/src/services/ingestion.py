import asyncio
import tempfile
from typing import Optional, Tuple
from uuid import UUID
import PyPDF2
from docx import Document
import docx2txt
import os
from pathlib import Path

from sqlalchemy.orm import Session
from qdrant_client import QdrantClient
from qdrant_client.http import models
from openai import OpenAI
import numpy as np

from src.models.database import BookContent, EmbeddingChunk
from src.models.schemas import BookContentCreate
from src.config.settings import settings


class IngestionService:
    def __init__(self, db: Session, qdrant_client: QdrantClient, openai_client: OpenAI):
        self.db = db
        self.qdrant_client = qdrant_client
        self.openai_client = openai_client
        self.chunk_size = settings.CHUNK_SIZE
        self.overlap_size = settings.OVERLAP_SIZE

    def parse_file(self, file_path: str, file_format: str) -> str:
        """Parse the uploaded file and extract text content."""
        text = ""
        
        if file_format.lower() == ".pdf":
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
        elif file_format.lower() == ".docx":
            text = docx2txt.process(file_path)
        elif file_format.lower() == ".doc":
            text = docx2txt.process(file_path)
        elif file_format.lower() == ".txt":
            with open(file_path, 'r', encoding='utf-8') as file:
                text = file.read()
        else:
            raise ValueError(f"Unsupported file format: {file_format}")
        
        return text

    def chunk_text(self, text: str) -> list[str]:
        """Split text into chunks of specified size with overlap."""
        # Simple tokenization by words
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), self.chunk_size - self.overlap_size):
            chunk_words = words[i:i + self.chunk_size]
            chunk_text = " ".join(chunk_words)
            chunks.append(chunk_text)
        
        return chunks

    def generate_embedding(self, text: str) -> list[float]:
        """Generate embedding for the given text using OpenAI API."""
        response = self.openai_client.embeddings.create(
            input=text,
            model="text-embedding-ada-002"
        )
        return response.data[0].embedding

    def create_qdrant_collection(self, collection_name: str):
        """Create a Qdrant collection for storing embeddings."""
        self.qdrant_client.recreate_collection(
            collection_name=collection_name,
            vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE),
        )

    def store_embeddings(self, book_id: UUID, chunks: list[str], collection_name: str):
        """Store embeddings in Qdrant with metadata."""
        points = []
        
        for idx, chunk in enumerate(chunks):
            embedding = self.generate_embedding(chunk)
            
            point = models.PointStruct(
                id=str(book_id) + f"_{idx}",
                vector=embedding,
                payload={
                    "book_id": str(book_id),
                    "chunk_index": idx,
                    "chunk_text": chunk
                }
            )
            points.append(point)
        
        self.qdrant_client.upsert(collection_name=collection_name, points=points)

    def process_book(self, file_path: str, book_info: BookContentCreate) -> UUID:
        """Process a book file: parse, chunk, embed, and store."""
        # Create book record in database
        book = BookContent(
            title=book_info.title,
            author=book_info.author,
            language=book_info.language,
            file_format=book_info.file_format,
            status="PROCESSING"
        )
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)

        try:
            # Parse the file
            text = self.parse_file(file_path, book_info.file_format)
            
            # Chunk the text
            chunks = self.chunk_text(text)
            
            # Create Qdrant collection for this book
            collection_name = f"book_{book.id}"
            self.create_qdrant_collection(collection_name)
            
            # Store embeddings in Qdrant
            self.store_embeddings(book.id, chunks, collection_name)
            
            # Update book status to PROCESSED
            book.status = "PROCESSED"
            self.db.commit()
            
            return book.id
            
        except Exception as e:
            # Update book status to FAILED
            book.status = "FAILED"
            self.db.commit()
            raise e

    def validate_file(self, file_path: str, file_format: str) -> bool:
        """Validate the uploaded file."""
        # Check file size
        file_size = os.path.getsize(file_path)
        if file_size > settings.MAX_FILE_SIZE:
            raise ValueError(f"File size exceeds maximum allowed size of {settings.MAX_FILE_SIZE} bytes")
        
        # Check file extension
        if file_format.lower() not in settings.ALLOWED_FILE_EXTENSIONS:
            raise ValueError(f"File format {file_format} is not supported")
        
        return True