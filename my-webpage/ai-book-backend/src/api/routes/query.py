from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from uuid import UUID

from src.database import get_db
from src.qdrant_client import get_qdrant_client
from src.openai_client import get_openai_client
from src.services.query import QueryService
from src.models.schemas import QueryResponse, QueryWithSelectionResponse
from src.config.settings import settings
from slowapi import Limiter
from slowapi.util import get_remote_address

# Initialize limiter
limiter = Limiter(key_func=get_remote_address)

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
@limiter.limit(settings.RATE_LIMIT)  # Apply rate limiting
async def query_book(
    book_id: UUID,
    question: str,
    user_id: UUID = None,
    db: Session = Depends(get_db),
    qdrant_client = Depends(get_qdrant_client),
    openai_client = Depends(get_openai_client)
):
    """Answer user questions using RAG pipeline."""
    try:
        # Initialize the query service
        query_service = QueryService(db, qdrant_client, openai_client)
        
        # Process the query
        result = query_service.query_book(question, book_id, user_id)
        
        return QueryResponse(
            query_id=result["query_id"],
            answer=result["answer"],
            sources=result["sources"],
            language=result["language"],
            processing_time_ms=result["processing_time_ms"]
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/query-with-selection", response_model=QueryWithSelectionResponse)
@limiter.limit(settings.RATE_LIMIT)  # Apply rate limiting
async def query_with_selection(
    book_id: UUID,
    question: str,
    selected_text: str,
    user_id: UUID = None,
    db: Session = Depends(get_db),
    qdrant_client = Depends(get_qdrant_client),
    openai_client = Depends(get_openai_client)
):
    """Answer questions strictly from user-selected text."""
    try:
        # Initialize the query service
        query_service = QueryService(db, qdrant_client, openai_client)
        
        # Process the query with selection
        result = query_service.query_with_selection(question, selected_text, book_id, user_id)
        
        return QueryWithSelectionResponse(
            query_id=result["query_id"],
            answer=result["answer"],
            selected_text_used=result["selected_text_used"],
            language=result["language"],
            processing_time_ms=result["processing_time_ms"]
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))