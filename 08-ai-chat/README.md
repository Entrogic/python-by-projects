# 08 — AI Chat

## Introduction

Build a CLI chat application that talks to OpenAI or Claude models.

## Prerequisites

- Python 3.13+
- API key from OpenAI or Anthropic
- Async Python basics

## What You'll Build

A terminal-based AI chat client with conversation history.

## Project Structure

```
08-ai-chat/
├── README.md
├── pyproject.toml
├── main.py
├── chat.py
├── history.py
└── .env.example
```

## Explanation

- `main.py` — CLI entry point
- `chat.py` — AI provider interface
- `history.py` — Conversation persistence

## Challenge

Add streaming responses with `rich.live`.

## Bonus Challenge

Support multiple AI providers (OpenAI + Anthropic).

## Next Project

[09 — RAG](../09-rag/)
