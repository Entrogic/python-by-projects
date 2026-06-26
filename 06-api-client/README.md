# 06 — API Client

## Introduction

Build a CLI client to interact with public APIs like OpenWeather and GitHub.

## Prerequisites

- Python 3.13+
- Basic understanding of HTTP and JSON
- `requests` or `httpx` library

## What You'll Build

A CLI tool that fetches weather data and GitHub repository info.

## Project Structure

```
06-api-client/
├── README.md
├── pyproject.toml
├── main.py
├── weather.py
├── github.py
├── client.py
└── tests/
    └── test_client.py
```

## Explanation

- `main.py` — CLI interface
- `weather.py` — OpenWeather API wrapper
- `github.py` — GitHub API wrapper
- `client.py` — Shared HTTP client

## Challenge

Add caching to avoid repeated API calls.

## Bonus Challenge

Add async support with `httpx` and `asyncio`.

## Next Project

[07 — FastAPI](../07-fastapi/)
