# API Contracts: Book RAG Chatbot

## Ingestion Service

### POST /ingest

Upload and embed book content.

**Request:**
```
POST /ingest
Content-Type: multipart/form-data

FormData:
- file: File (the book file to upload)
- title: String (optional, book title)
- author: String (optional, book author)
- language: String (optional, language code - 'en' or 'ur', defaults to 'en')
```

**Responses:**
- `200 OK`: Book content successfully uploaded and processing started
```
{
  "id": "uuid",
  "title": "string",
  "author": "string",
  "status": "PROCESSING",
  "message": "Book ingestion started successfully"
}
```
- `400 Bad Request`: Invalid file format or missing required fields
```
{
  "error": "string",
  "message": "string"
}
```
- `413 Payload Too Large`: File exceeds size limits
```
{
  "error": "FILE_TOO_LARGE",
  "message": "File exceeds maximum size limit of X MB"
}
```

## Query Service

### POST /query

Answer user questions using RAG pipeline.

**Request:**
```
POST /query
Content-Type: application/json

{
  "question": "string",
  "book_id": "uuid",
  "language": "string" (optional, language code - 'en' or 'ur', defaults to 'en')
}
```

**Responses:**
- `200 OK`: Query processed successfully
```
{
  "query_id": "uuid",
  "answer": "string",
  "sources": [
    {
      "chunk_id": "uuid",
      "text": "string",
      "similarity": "number"
    }
  ],
  "language": "string",
  "processing_time_ms": "number"
}
```
- `400 Bad Request`: Invalid request parameters
```
{
  "error": "string",
  "message": "string"
}
```
- `404 Not Found`: Book content not found
```
{
  "error": "BOOK_NOT_FOUND",
  "message": "The specified book content was not found"
}
```

## Query with Selection Service

### POST /query-with-selection

Answer questions strictly from user-selected text.

**Request:**
```
POST /query-with-selection
Content-Type: application/json

{
  "question": "string",
  "selected_text": "string",
  "book_id": "uuid",
  "language": "string" (optional, language code - 'en' or 'ur', defaults to 'en')
}
```

**Responses:**
- `200 OK`: Query processed successfully
```
{
  "query_id": "uuid",
  "answer": "string",
  "selected_text_used": "string",
  "language": "string",
  "processing_time_ms": "number"
}
```
- `400 Bad Request`: Invalid request parameters
```
{
  "error": "string",
  "message": "string"
}
```
- `404 Not Found`: Book content not found
```
{
  "error": "BOOK_NOT_FOUND",
  "message": "The specified book content was not found"
}
```

## Additional Endpoints

### GET /books

List all available books.

**Request:**
```
GET /books
```

**Responses:**
- `200 OK`
```
{
  "books": [
    {
      "id": "uuid",
      "title": "string",
      "author": "string",
      "language": "string",
      "status": "string",
      "created_at": "datetime"
    }
  ]
}
```

### GET /books/{book_id}

Get details about a specific book.

**Request:**
```
GET /books/{book_id}
```

**Responses:**
- `200 OK`
```
{
  "id": "uuid",
  "title": "string",
  "author": "string",
  "language": "string",
  "status": "string",
  "file_format": "string",
  "created_at": "datetime",
  "updated_at": "datetime",
  "metadata": "object"
}
```
- `404 Not Found`: Book not found
```
{
  "error": "BOOK_NOT_FOUND",
  "message": "The specified book content was not found"
}
```