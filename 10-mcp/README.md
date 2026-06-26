# 10 — MCP

## Introduction

Build a Model Context Protocol (MCP) server that exposes tools and resources to AI clients.

## Prerequisites

- Python 3.13+
- RAG project or equivalent
- Understanding of client-server architecture

## What You'll Build

An MCP server that AI applications can connect to for tools and data.

## Project Structure

```
10-mcp/
├── README.md
├── pyproject.toml
├── main.py
├── server.py
├── tools.py
├── resources.py
└── tests/
    └── test_server.py
```

## Explanation

- `main.py` — Server entry point
- `server.py` — MCP server configuration
- `tools.py` — Custom tool definitions
- `resources.py` — Data resource handlers

## Challenge

Connect the server to a real database.

## Bonus Challenge

Build a client that uses multiple MCP servers.

## Next Project

[11 — AI Agent](../11-ai-agent/)
