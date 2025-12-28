import os
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # API Keys
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    QDRANT_API_KEY: str = os.getenv("QDRANT_API_KEY", "")
    QDRANT_HOST: str = os.getenv("QDRANT_HOST", "localhost")
    
    # Database
    NEON_DB_URL: str = os.getenv("NEON_DB_URL", "postgresql://localhost/book_rag_db")
    
    # Redis for caching
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # Application
    APP_NAME: str = "Book RAG Chatbot"
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Book RAG Chatbot API"
    
    # CORS
    ALLOWED_ORIGINS: List[str] = ["*"]  # In production, specify exact origins
    
    # File upload
    MAX_FILE_SIZE: int = 100 * 1024 * 1024  # 100MB in bytes
    ALLOWED_FILE_EXTENSIONS: List[str] = [".pdf", ".doc", ".docx", ".txt"]
    
    # Rate limiting
    RATE_LIMIT: str = "10/minute"  # 10 requests per minute per IP
    
    # Bilingual support
    SUPPORTED_LANGUAGES: List[str] = ["en", "ur"]  # English and Urdu
    
    # Processing
    CHUNK_SIZE: int = 1000  # Number of tokens per chunk
    OVERLAP_SIZE: int = 100  # Number of tokens to overlap between chunks
    
    class Config:
        env_file = ".env"


settings = Settings()