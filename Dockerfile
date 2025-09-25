FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# System deps (optional)
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl ca-certificates && \
    rm -rf /var/lib/apt/lists/*

COPY pyproject.toml /app/
COPY what2eat /app/what2eat

RUN pip install --upgrade pip && \
    pip install --no-cache-dir -e .

EXPOSE 8080

ENV PORT=8080
CMD ["gunicorn", "what2eat.wsgi:app", "--bind", "0.0.0.0:8080", "--workers", "2", "--threads", "8", "--timeout", "60"]


