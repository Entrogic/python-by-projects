# 03 — CLI Todo

## Introduction

Build a feature-rich todo application for the command line with categories, priorities, and due dates.

## Prerequisites

- Python 3.13+
- CLI Notes project or equivalent knowledge

## What You'll Build

A todo CLI with add, list, complete, delete, and filter operations.

## Project Structure

```
03-cli-todo/
├── README.md
├── pyproject.toml
├── main.py
├── storage.py
├── models.py
└── data/
    └── todos.json
```

## Explanation

- `main.py` — CLI entry point with argument parsing
- `storage.py` — JSON persistence layer
- `models.py` — Todo dataclass with validation

## Challenge

Add recurring todos (daily, weekly, monthly).

## Bonus Challenge

Export todos to CSV or Markdown.

## Next Project

[04 — Password Manager](../04-password-manager/)
