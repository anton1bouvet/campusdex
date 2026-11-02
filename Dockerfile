# Multi-stage : l'image finale ne contient pas les outils de construction.
FROM python:3.12-slim AS builder

WORKDIR /build
COPY pyproject.toml .
RUN pip install --no-cache-dir --prefix=/install .

# -----------------------------------------------------------------------------
FROM python:3.12-slim

# Ne jamais tourner en root dans un conteneur applicatif.
RUN useradd --create-home --uid 1000 app

COPY --from=builder /install /usr/local
WORKDIR /app
COPY --chown=app:app main.py .
COPY --chown=app:app src/ src/

USER app
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
