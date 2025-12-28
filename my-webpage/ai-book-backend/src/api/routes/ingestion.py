from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import Optional
from uuid import UUID
import tempfile
import os

from src.database import get_db
from src.qdrant_client import get_qdrant_client
from src.openai_client import get_openai_client
from src.services.ingestion import IngestionService
from src.models.database import BookContent
from src.models.schemas import IngestionResponse, BookContentCreate
from src.utils.file_parser import FileParser
from src.config.settings import settings

router = APIRouter()


@router.post("/ingest", response_model=IngestionResponse)
async def ingest_book(
    file: UploadFile = File(...),
    title: Optional[str] = None,
    author: Optional[str] = None,
    language: Optional[str] = "en",
    db: Session = Depends(get_db),
    qdrant_client = Depends(get_qdrant_client),
    openai_client = Depends(get_openai_client)
):
    """Upload and embed book content."""
    # Validate file extension
    if not FileParser.validate_file_extension(file.filename, settings.ALLOWED_FILE_EXTENSIONS):
        raise HTTPException(
            status_code=400,
            detail=f"File format not supported. Allowed formats: {settings.ALLOWED_FILE_EXTENSIONS}"
        )
    
    # Create a temporary file to save the uploaded content
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as temp_file:
        # Save the uploaded file to the temporary location
        content = await file.read()
        temp_file.write(content)
        temp_file_path = temp_file.name
    
    try:
        # Validate file size
        if not FileParser.validate_file_size(temp_file_path, settings.MAX_FILE_SIZE):
            raise HTTPException(
                status_code=413,
                detail=f"File size exceeds maximum allowed size of {settings.MAX_FILE_SIZE} bytes"
            )
        
        # Create book info
        book_info = BookContentCreate(
            title=title or os.path.splitext(file.filename)[0],
            author=author or "Unknown",
            language=language,
            file_format=os.path.splitext(file.filename)[1]
        )
        
        # Initialize the ingestion service
        ingestion_service = IngestionService(db, qdrant_client, openai_client)
        
        # Process the book
        book_id = ingestion_service.process_book(temp_file_path, book_info)
        
        # Get the book from database to return details
        book = db.query(BookContent).filter(BookContent.id == book_id).first()
        
        return IngestionResponse(
            id=book.id,
            title=book.title,
            author=book.author,
            status=book.status,
            message="Book ingestion started successfully"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    finally:
        # Clean up the temporary file
        os.unlink(temp_file_path)