# Virtual Environment

## Create

```bash
python -m venv .venv
```

## Activate

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```powershell
.venv\Scripts\activate
```

## Install Packages

```bash
pip install requests
```

## Freeze Dependencies

```bash
pip freeze > requirements.txt
```

## Using uv

```bash
uv venv
uv sync
```
