# Book RAG Chatbot

This is a Retrieval-Augmented Generation (RAG) chatbot that allows users to ask questions about book content and receive accurate answers based only on the book's information. The system also supports answering questions based specifically on selected text portions.

## Features

- **Book Ingestion**: Upload book files (PDF, DOC, DOCX, TXT) to be processed and indexed
- **Question Answering**: Ask questions about the book content and receive accurate answers
- **Selected Text Querying**: Ask questions specifically about selected text portions
- **Bilingual Support**: Supports both English and Urdu languages
- **Secure API Keys**: API keys stored in environment variables
- **Rate Limiting**: Prevents abuse with rate limiting on all endpoints
- **Modular Architecture**: Clean, modular code structure for maintainability

## Tech Stack

- **Backend**: FastAPI (Python)
- **Databases**: 
  - Neon Serverless Postgres (for metadata, logs, and feedback)
  - Qdrant Cloud (for vector embeddings)
- **AI SDKs**: OpenAI Agents/ChatKit
- **Frontend**: Node.js (separate repository)

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set up environment variables in a `.env` file:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   QDRANT_API_KEY=your_qdrant_api_key_here
   QDRANT_HOST=your_qdrant_host_url_here
   NEON_DB_URL=postgresql://your_neon_db_connection_string_here
   REDIS_URL=redis://localhost:6379
   ```
5. Run the application:
   ```bash
   uvicorn src.main:app --reload
   ```

## API Endpoints

### Ingestion
- `POST /api/v1/ingest` - Upload and embed book content

### Query
- `POST /api/v1/query` - Answer user questions using RAG pipeline
- `POST /api/v1/query-with-selection` - Answer questions based on selected text

### Books
- `GET /api/v1/books` - List all available books
- `GET /api/v1/books/{book_id}` - Get details about a specific book

## Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key
- `QDRANT_API_KEY`: Your Qdrant API key
- `QDRANT_HOST`: Your Qdrant host URL
- `NEON_DB_URL`: Your Neon Postgres database connection string
- `REDIS_URL`: Redis URL for caching and rate limiting

## Architecture

The application follows a modular architecture with the following components:

- `src/main.py`: FastAPI application entry point
- `src/config/`: Configuration and settings management
- `src/models/`: Database models and Pydantic schemas
- `src/services/`: Business logic services (ingestion, query, embedding)
- `src/utils/`: Utility functions (file parsing, language detection)
- `src/api/routes/`: API endpoints
- `src/middleware/`: Middleware components (rate limiting)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Specify your license here]