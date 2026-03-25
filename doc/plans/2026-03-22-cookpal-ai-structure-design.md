# CookPal AI File Structure Design

**Date:** 2026-03-22
**Project:** CookPal AI
**Topic:** Initial File Structure Setup

## Overview
This design documents the initial file and folder structure for the CookPal AI project, as requested by the user from a reference HTML design. The structure is designed to be highly modular, separating core AI logic, RAG (Retrieval-Augmented Generation) systems, and specific AI features.

## Structure Details

### Project Root
- `.env`: Environment variables (API keys, URLs).
- `.env.example`: Template for environment variables.
- `requirements.txt`: Python dependencies.
- `pyproject.toml`: Project metadata and tool configuration.
- `README.md`: Setup documentation.

### Core Modules
- `config/`: Application settings and prompt templates.
- `core/`: LLM wrappers, embedding handlers, and chat history management.

### RAG System
- `rag/`: All RAG-related logic including retrieval, indexing, chunking, and the orchestration pipeline.
- `data/`: Knowledge base documents categorized by type (recipes, nutrition, ingredients).

### AI Features & Chatbot
- `features/`: Specific AI capabilities (recipe generation, meal planning, etc.).
- `chatbot/`: Main entry point for the AI agent and intent classification.

### Database & API
- `database/`: Database clients and migration scripts (Supabase/pgvector).
- `api/`: FastAPI based routes and Pydantic schemas.

### Testing
- `tests/`: Automated unit and integration tests.

## Implementation Plan
1. Create all top-level directories.
2. Create all Python package directories with `__init__.py`.
3. Create all empty boilerplate files as specified in the reference HTML.
4. (Ongoing) Populate these modules with logic.
