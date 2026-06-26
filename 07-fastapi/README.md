# 07 — FastAPI

## Introduction

Build a REST API with FastAPI, Pydantic, SQLite, and type hints.

## Prerequisites

- Python 3.13+
- API concepts
- JSON

## What You'll Build

A full-featured REST API with CRUD operations, validation, and documentation.

## Project Structure

```
07-fastapi/
├── README.md
├── pyproject.toml
├── main.py
├── models.py
├── database.py
├── routers/
│   ├── items.py
│   └── users.py
└── tests/
    └── test_api.py
```

## Explanation

- `main.py` — FastAPI app setup
- `models.py` — Pydantic schemas
- `database.py` — SQLite with SQLAlchemy
- `routers/` — Route handlers

## Challenge

Add authentication with JWT tokens.

## Bonus Challenge

Deploy to Railway or Render.

## Next Project

[08 — AI Chat](../08-ai-chat/)
