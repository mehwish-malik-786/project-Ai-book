from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config.settings import settings

# Initialize FastAPI app
app = FastAPI(
    title="Book RAG Chatbot API",
    description="API for a Retrieval-Augmented Generation (RAG) chatbot that answers questions about book content",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Book RAG Chatbot API is running!"}

@app.get("/health") 
def health_check():
    return {"status": "healthy"}