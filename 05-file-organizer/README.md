# 05 — File Organizer

## Introduction

Build a tool that automatically organizes files in a directory by type, date, or custom rules.

## Prerequisites

- Python 3.13+
- File system operations (`os`, `shutil`)

## What You'll Build

A file organizer that sorts files into categorized folders.

## Project Structure

```
05-file-organizer/
├── README.md
├── pyproject.toml
├── main.py
├── organizer.py
├── rules.py
└── tests/
    └── test_organizer.py
```

## Explanation

- `main.py` — CLI entry point
- `organizer.py` — Core file-moving logic
- `rules.py` — Categorization rules configuration

## Challenge

Add dry-run mode that only previews changes.

## Bonus Challenge

Watch a directory in real-time using `watchdog`.

## Next Project

[06 — API Client](../06-api-client/)
