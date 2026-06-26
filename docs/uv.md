# uv — Python Package Manager

## Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Create Project

```bash
uv init my-project
```

## Create Virtual Environment

```bash
uv venv
```

## Install Dependencies

```bash
uv add requests
```

## Remove Dependencies

```bash
uv remove requests
```

## Sync Environment

```bash
uv sync
```

## Run Script

```bash
uv run main.py
```

## Lock File

uv uses `uv.lock` to lock dependencies, similar to `package-lock.json`.

## Why uv?

- 10-100x faster than pip
- Built-in virtual environment management
- Lock file for reproducible builds
- Single binary, no Python required
