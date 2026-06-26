# 02 — CLI Notes

## Introduction

Build a command-line note-taking application. Create, list, view, edit, and delete notes from your terminal.

## Prerequisites

- Python 3.13+
- Basic Python syntax
- Familiarity with JSON

## What You'll Build

A CLI app that stores notes as JSON files with full CRUD operations.

## Project Structure

```
02-cli-notes/
├── README.md
├── pyproject.toml
├── main.py
├── storage.py
├── utils.py
└── data/
    └── notes.json
```

## Explanation

- `main.py` — Entry point and CLI logic
- `storage.py` — JSON file read/write operations
- `utils.py` — Helper functions (validation, formatting)
- `data/notes.json` — Persistent storage file

## Challenge

Add tags to notes and implement a search by tag feature.

## Bonus Challenge

Add color-coded output using the `rich` library.

## Next Project

[03 — CLI Todo](../03-cli-todo/)
