# Data Model: Book RAG Chatbot

## Entities

### Book Content
- **id**: UUID (Primary Key)
- **title**: String (Book title)
- **author**: String (Book author)
- **language**: String (Language code - e.g., 'en', 'ur')
- **file_path**: String (Path to original file)
- **file_format**: String (PDF, DOC, DOCX, TXT)
- **status**: Enum (PROCESSING, PROCESSED, FAILED)
- **created_at**: DateTime
- **updated_at**: DateTime
- **metadata**: JSON (Additional book metadata)

### Embedding Chunk
- **id**: UUID (Primary Key)
- **book_content_id**: UUID (Foreign Key to Book Content)
- **chunk_text**: Text (The actual text chunk)
- **chunk_index**: Integer (Sequential index of the chunk)
- **embedding_vector**: Vector (The embedding vector stored in Qdrant)
- **token_count**: Integer (Number of tokens in the chunk)
- **created_at**: DateTime

### Query Log
- **id**: UUID (Primary Key)
- **user_id**: UUID (Optional - for registered users)
- **session_id**: UUID (To group related queries)
- **query_text**: Text (The original query)
- **query_language**: String (Language code - e.g., 'en', 'ur')
- **response_text**: Text (The response generated)
- **book_content_id**: UUID (Foreign Key to Book Content queried)
- **selected_text**: Text (If query was for selected text only)
- **query_type**: Enum (GENERAL, SELECTION)
- **response_time_ms**: Integer (Time taken to generate response)
- **created_at**: DateTime
- **feedback_score**: Integer (Optional - user feedback rating)

### User Feedback
- **id**: UUID (Primary Key)
- **query_log_id**: UUID (Foreign Key to Query Log)
- **user_id**: UUID (Optional - for registered users)
- **feedback_type**: Enum (POSITIVE, NEGATIVE, ACCURATE, INACCURATE)
- **feedback_text**: Text (Optional - user comments)
- **created_at**: DateTime

### Selection Context
- **id**: UUID (Primary Key)
- **book_content_id**: UUID (Foreign Key to Book Content)
- **selected_text**: Text (The selected text)
- **start_position**: Integer (Start position in the book)
- **end_position**: Integer (End position in the book)
- **created_at**: DateTime

## Relationships

- Book Content (1) → Embedding Chunk (Many)
- Book Content (1) → Query Log (Many)
- Query Log (1) → User Feedback (Many, optional)
- Book Content (1) → Selection Context (Many, optional)

## Validation Rules

### Book Content
- Title and author are required
- File format must be one of the supported formats
- Status must be one of the defined enum values

### Embedding Chunk
- Book content ID must reference an existing book
- Chunk text must not be empty
- Token count must be positive

### Query Log
- Query text is required
- Query language must be supported (en, ur)
- Response time must be positive
- Book content ID must reference an existing book

### User Feedback
- Query log ID must reference an existing query log
- Feedback type must be one of the defined enum values

## State Transitions

### Book Content Status
- PENDING → PROCESSING (when ingestion starts)
- PROCESSING → PROCESSED (when ingestion completes successfully)
- PROCESSING → FAILED (when ingestion fails)
- FAILED → PROCESSING (when retrying)

## Indexes

- Book Content: Index on (title, author)
- Embedding Chunk: Index on (book_content_id, chunk_index)
- Query Log: Index on (book_content_id, created_at, user_id)
- User Feedback: Index on (query_log_id, created_at)