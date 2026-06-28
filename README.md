# AI Knowledge Platform

A modular FastAPI-based knowledge platform scaffolding for document ingestion, retrieval, and Q&A.

## Goals

- Provide a production-ready architecture for RAG-based chatbots.
- Keep business logic separate from API and infrastructure.
- Support future multi-tenant, reporting, dashboard, and workflow features.

## Project structure

- `app/` - application source code
- `app/api/` - FastAPI endpoints and routers
- `app/core/` - configuration, logging, and shared utilities
- `app/services/` - business service layer
- `app/repositories/` - persistence abstractions
- `app/db/` - database session and models
- `app/clients/` - external provider adapters
- `app/workers/` - background job and worker entrypoints
- `tests/` - unit and integration tests
- `docs/` - architecture and design documentation
- `docker/` - container definitions and compose setup
