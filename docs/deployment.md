# Deployment

## FastAPI Deployment

### Using uvicorn

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Docker

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Platforms

- Railway
- Render
- Fly.io
- DigitalOcean App Platform
- Hetzner

## CLI Apps

CLI tools can be distributed as:

- PyPI package (`pip install`)
- Binary with PyInstaller
- Docker image

## Environment Variables

```python
import os

DATABASE_URL = os.getenv("DATABASE_URL")
API_KEY = os.getenv("API_KEY")
```
