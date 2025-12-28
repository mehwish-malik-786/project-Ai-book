from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List

from src.database import get_db
from src.models.database import BookContent
from src.models.schemas import BookListResponse, BookDetailResponse
from src.config.settings import settings
from slowapi import Limiter
from slowapi.util import get_remote_address

# Initialize limiter
limiter = Limiter(key_func=get_remote_address)

router = APIRouter()


@router.get("/books", response_model=BookListResponse)
@limiter.limit("20/minute")  # Apply rate limiting
async def list_books(
    db: Session = Depends(get_db)
):
    """List all available books."""
    try:
        books = db.query(BookContent).all()
        return BookListResponse(books=books)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/books/{book_id}", response_model=BookDetailResponse)
@limiter.limit("20/minute")  # Apply rate limiting
async def get_book(
    book_id: UUID,
    db: Session = Depends(get_db)
):
    """Get details about a specific book."""
    try:
        book = db.query(BookContent).filter(BookContent.id == book_id).first()
        
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        
        return book
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))