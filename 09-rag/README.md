# 09 — RAG

## Introduction

Build a Retrieval-Augmented Generation system that answers questions from your documents.

## Prerequisites

- Python 3.13+
- AI Chat project or equivalent
- OpenAI API key

## What You'll Build

A CLI tool that ingests documents and answers questions using RAG.

## Project Structure

```
09-rag/
├── README.md
├── pyproject.toml
├── main.py
├── ingest.py
├── embed.py
├── retrieve.py
├── generate.py
└── docs/
    └── sample.txt
```

## Explanation

- `main.py` — CLI interface
- `ingest.py` — Document loading and chunking
- `embed.py` — Text embedding generation
- `retrieve.py` — Vector similarity search
- `generate.py` — LLM answer generation

## Challenge

Add support for PDF documents.

## Bonus Challenge

Use ChromaDB for persistent vector storage.

## Next Project

[10 — MCP](../10-mcp/)
