from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, UUID, ForeignKey, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import uuid

Base = declarative_base()

# Book Content Model
class BookContent(Base):
    __tablename__ = "book_content"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    language = Column(String, nullable=False)  # 'en', 'ur'
    file_path = Column(String, nullable=True)
    file_format = Column(String, nullable=False)  # 'PDF', 'DOC', 'DOCX', 'TXT'
    status = Column(String, nullable=False, default="PENDING")  # 'PENDING', 'PROCESSING', 'PROCESSED', 'FAILED'
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    metadata = Column(JSON, nullable=True)  # Additional book metadata


# Embedding Chunk Model
class EmbeddingChunk(Base):
    __tablename__ = "embedding_chunks"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    book_content_id = Column(UUID(as_uuid=True), ForeignKey("book_content.id"), nullable=False)
    chunk_text = Column(Text, nullable=False)
    chunk_index = Column(Integer, nullable=False)
    # embedding_vector would be stored in Qdrant, not in Postgres
    token_count = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    book_content = relationship("BookContent", back_populates="chunks")


# Query Log Model
class QueryLog(Base):
    __tablename__ = "query_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=True)  # Optional - for registered users
    session_id = Column(UUID(as_uuid=True), nullable=True)  # To group related queries
    query_text = Column(Text, nullable=False)
    query_language = Column(String, nullable=False)  # 'en', 'ur'
    response_text = Column(Text, nullable=False)
    book_content_id = Column(UUID(as_uuid=True), ForeignKey("book_content.id"), nullable=False)
    selected_text = Column(Text, nullable=True)  # If query was for selected text only
    query_type = Column(String, nullable=False, default="GENERAL")  # 'GENERAL', 'SELECTION'
    response_time_ms = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    feedback_score = Column(Integer, nullable=True)  # Optional - user feedback rating
    
    # Relationship
    book_content = relationship("BookContent")


# User Feedback Model
class UserFeedback(Base):
    __tablename__ = "user_feedback"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    query_log_id = Column(UUID(as_uuid=True), ForeignKey("query_logs.id"), nullable=False)
    user_id = Column(UUID(as_uuid=True), nullable=True)  # Optional - for registered users
    feedback_type = Column(String, nullable=False)  # 'POSITIVE', 'NEGATIVE', 'ACCURATE', 'INACCURATE'
    feedback_text = Column(Text, nullable=True)  # Optional - user comments
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    query_log = relationship("QueryLog")


# Selection Context Model
class SelectionContext(Base):
    __tablename__ = "selection_context"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    book_content_id = Column(UUID(as_uuid=True), ForeignKey("book_content.id"), nullable=False)
    selected_text = Column(Text, nullable=False)
    start_position = Column(Integer, nullable=False)  # Start position in the book
    end_position = Column(Integer, nullable=False)  # End position in the book
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    book_content = relationship("BookContent")


# Establish relationships
BookContent.chunks = relationship("EmbeddingChunk", order_by=EmbeddingChunk.chunk_index, back_populates="book_content")