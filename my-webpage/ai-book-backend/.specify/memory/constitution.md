<!-- SYNC IMPACT REPORT
Version change: N/A (initial creation) → 1.0.0
Modified principles: N/A
Added sections: All principles and sections (initial creation)
Removed sections: N/A
Templates requiring updates:
- .specify/templates/plan-template.md: ⚠ pending
- .specify/templates/spec-template.md: ⚠ pending
- .specify/templates/tasks-template.md: ⚠ pending
- .specify/templates/commands/*.md: ⚠ pending
- README.md: ⚠ pending
Follow-up TODOs: None
-->

# AI Book Backend Constitution

## Core Principles

### I. Context-Aware Response Generation
All responses must strictly adhere to the book context or user-selected text; No hallucinations or responses based on external knowledge; Explicitly indicate when information is not available in the provided context.

### II. Technology Stack Compliance
Use FastAPI for backend API development, Neon Postgres for data persistence, Qdrant Cloud for vector storage, and OpenAI Agents/ChatKit for AI interactions; Maintain compatibility with Node.js frontend integration.

### III. Bilingual Support (NON-NEGOTIABLE)
Implement full support for both English and Urdu languages; Ensure proper internationalization and localization; Text processing and responses must handle both languages seamlessly.

### IV. Security-First Approach
Secure all environment keys using .env files; Never commit sensitive information to version control; Implement proper authentication and authorization mechanisms.

### V. Modular Architecture
Design with modular, decoupled components; Each module should be independently testable and maintainable; Follow clean architecture principles for long-term maintainability.

### VI. Error Handling and Resilience
Implement comprehensive error handling throughout the application; Provide meaningful error messages to users; Ensure system resilience under various failure conditions.

## Additional Constraints

Technology stack requirements: FastAPI, Neon Postgres, Qdrant Cloud, OpenAI Agents/ChatKit, Node.js frontend
Deployment policy: Ready for hackathon deployment with minimal configuration
Performance standards: Optimized for RAG (Retrieval-Augmented Generation) operations
Compliance: Follow data privacy and security best practices

## Development Workflow

Code review requirements: All changes must pass peer review
Testing gates: Unit tests, integration tests, and end-to-end tests must pass
Quality standards: Code must follow established patterns and pass linting
Deployment approval: Automated CI/CD pipeline with manual approval for production

## Governance

This constitution supersedes all other development practices; Amendments require documentation, team approval, and migration plan; All PRs and reviews must verify compliance with these principles; Complexity must be justified with clear benefits.

**Version**: 1.0.0 | **Ratified**: 2025-12-28 | **Last Amended**: 2025-12-28
