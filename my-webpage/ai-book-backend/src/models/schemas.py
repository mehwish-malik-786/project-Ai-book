from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime
from uuid import UUID


# Book Content Schemas
class BookContentBase(BaseModel):
    title: str
    author: str
    language: str  # 'en', 'ur'
    file_format: str  # 'PDF', 'DOC', 'DOCX', 'TXT'
    status: str = "PENDING"  # 'PENDING', 'PROCESSING', 'PROCESSED', 'FAILED'


class BookContentCreate(BookContentBase):
    pass


class BookContentUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    status: Optional[str] = None


class BookContent(BookContentBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    metadata: Optional[Dict[str, Any]] = None

    class Config:
        from_attributes = True


# Query Log Schemas
class QueryLogBase(BaseModel):
    query_text: str
    query_language: str  # 'en', 'ur'
    response_text: str
    book_content_id: UUID
    query_type: str = "GENERAL"  # 'GENERAL', 'SELECTION'
    response_time_ms: int
    feedback_score: Optional[int] = None


class QueryLogCreate(QueryLogBase):
    user_id: Optional[UUID] = None
    session_id: Optional[UUID] = None
    selected_text: Optional[str] = None


class QueryLog(QueryLogBase):
    id: UUID
    user_id: Optional[UUID] = None
    session_id: Optional[UUID] = None
    selected_text: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# User Feedback Schemas
class UserFeedbackBase(BaseModel):
    query_log_id: UUID
    feedback_type: str  # 'POSITIVE', 'NEGATIVE', 'ACCURATE', 'INACCURATE'


class UserFeedbackCreate(UserFeedbackBase):
    user_id: Optional[UUID] = None
    feedback_text: Optional[str] = None


class UserFeedback(UserFeedbackBase):
    id: UUID
    user_id: Optional[UUID] = None
    feedback_text: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# Selection Context Schemas
class SelectionContextBase(BaseModel):
    book_content_id: UUID
    selected_text: str
    start_position: int
    end_position: int


class SelectionContextCreate(SelectionContextBase):
    pass


class SelectionContext(SelectionContextBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


# Ingestion Response Schemas
class IngestionResponse(BaseModel):
    id: UUID
    title: str
    author: str
    status: str
    message: str


# Query Response Schemas
class QueryResponse(BaseModel):
    query_id: UUID
    answer: str
    sources: List[Dict[str, Any]]
    language: str
    processing_time_ms: int


# Query with Selection Response Schemas
class QueryWithSelectionResponse(BaseModel):
    query_id: UUID
    answer: str
    selected_text_used: str
    language: str
    processing_time_ms: int


# Book List Response Schemas
class BookListResponse(BaseModel):
    books: List[BookContent]


# Book Detail Response Schemas
class BookDetailResponse(BookContent):
    pass