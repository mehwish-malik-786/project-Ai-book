# Research Summary: Book RAG Chatbot

## API Key Configuration

### Decision: Secure API Key Management
Use environment variables (.env files) to store all sensitive API keys and connection strings.

### Rationale:
- Follows security best practices
- Aligns with the constitution's Security-First Approach principle
- Prevents accidental exposure in version control

### API Keys and Connection Strings:
- **OpenAI API Key**: `sk-...` (to be provided by user)
- **Qdrant Cloud URL**: `https://...` (to be provided by user)
- **Qdrant Cloud API Key**: `...` (to be provided by user)
- **Neon Postgres Connection String**: `postgresql://...` (to be provided by user)

## File Format Support

### Decision: Support Common Document Formats
Support PDF, DOC, DOCX, and TXT formats initially, with potential for expansion.

### Rationale:
- These are the most common formats for book content
- Libraries exist with good support for these formats
- Can be extended later if needed

### Libraries Selected:
- **PyPDF2** or **pdfplumber** for PDF parsing
- **python-docx** for DOCX parsing
- **docx2txt** for DOC parsing
- Standard file reading for TXT

### Alternatives Considered:
- Supporting additional formats like EPUB, MOBI
- Using a single library that handles multiple formats (like Unstructured)

## Rate Limiting Strategy

### Decision: Implement Token Bucket Algorithm with User-Based Limits
Use a FastAPI middleware with a token bucket algorithm for rate limiting.

### Rationale:
- More flexible than simple request counting
- Allows for burst requests within limits
- User-based limits provide better fairness than IP-based

### Proposed Limits:
- **/ingest endpoint**: 5 requests per hour per user
- **/query endpoint**: 100 requests per hour per user
- **/query-with-selection endpoint**: 100 requests per hour per user

### Libraries:
- **slowapi** - FastAPI-compatible rate limiting middleware
- **redis** - for storing rate limit counters across instances

### Alternatives Considered:
- Simple request counting
- IP-based rate limiting (rejected in favor of user-based for better UX)

## Caching Implementation

### Decision: Redis-Based Response Caching
Implement Redis caching for frequently asked questions and common query patterns.

### Rationale:
- Fast in-memory retrieval
- Good integration with Python/FastAPI
- Supports expiration and invalidation

### Strategy:
- Cache responses for identical queries for 1 hour
- Invalidate cache when new book content is ingested
- Cache embedding results during ingestion

### Libraries:
- **redis-py** for Redis integration
- **fastapi-cache2** for integration with FastAPI

### Alternatives Considered:
- In-memory caching (limited scalability)
- Database caching (slower retrieval)

## Bilingual Processing

### Decision: Multi-Language Embedding Models with Language Detection
Use embedding models that support multiple languages and implement language detection.

### Rationale:
- OpenAI's models have good support for both English and Urdu
- Language detection ensures appropriate processing
- Maintains quality across both languages

### Implementation:
- Use OpenAI's text-embedding-ada-002 model which supports multiple languages
- Implement language detection using **langdetect** library
- Process queries in the detected language context

### Challenges:
- Urdu text processing may require additional preprocessing
- Tokenization differences between English and Urdu

### Libraries:
- **langdetect** for language detection
- **urduhack** for Urdu-specific text processing (if needed)

### Alternatives Considered:
- Separate models for each language (more complex)
- Translation to English before processing (potential meaning loss)