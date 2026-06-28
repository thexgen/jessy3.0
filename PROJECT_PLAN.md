# AI Knowledge Platform

> Version: 0.1
> Status: Planning

---

# 1. Project Vision

Build a production-ready AI Knowledge Platform where organizations can upload their knowledge (PDFs, documents, etc.) and users can interact with it through an intelligent chatbot.

The project should be modular, scalable, and designed for future enterprise features such as reports, analytics, workflows, and AI agents.

---

# 2. Current Scope (Phase 1)

The first goal is to build a Q&A chatbot using RAG (Retrieval-Augmented Generation).

Features:

- Admin can upload PDF documents.
- Documents are processed and indexed.
- Users can ask questions.
- AI answers only from uploaded knowledge.
- Chat history is stored.

---

# 3. Future Scope

The architecture should support future features without major changes.

Possible future modules:

- Excel & CSV support
- DOCX support
- OCR
- Reports
- Transaction Analysis
- Dashboard
- AI Agents
- Workflow Automation
- Export System
- Multi-company Support

---

# 4. Technology Stack

Backend

- Python
- FastAPI

Database

- PostgreSQL

Vector Database

- Qdrant

LLM

- Gemini (initially)

Embeddings

- To be finalized

Frontend

- React + Vite (planned)

---

# 5. Architecture

Architecture Style:

- Modular Monolith

Layers:

- API
- Services
- Repositories
- Database
- Vector Store

Business logic should remain independent from FastAPI.

---

# 6. Development Principles

- Keep it simple.
- Avoid over-engineering.
- Build for scalability.
- One responsibility per service.
- No business logic inside API routes.
- Keep external providers replaceable.
- Write clean and readable code.

---

# 7. Development Workflow

For every feature:

1. Discuss
2. Design
3. Review
4. Implement
5. Test
6. Commit

Never skip design.

---

# 8. Current Sprint

Sprint 1 — Foundation

Goals:

- Setup project
- Setup FastAPI
- Setup PostgreSQL
- Setup Qdrant
- Docker setup
- Basic folder structure

---

# 9. Project Status

Current Phase:
Planning

Current Sprint:
Sprint 1

Status:
Not Started

# 10. Project Rules

- Every major decision must be documented.
- Never implement without discussing the design first.
- Keep commits small and meaningful.
- Prefer readability over clever code.
- Build features that can scale.
- If a new dependency is introduced, document why.
