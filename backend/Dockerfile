FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Install uv for fast dependency resolution
RUN pip install --no-cache-dir uv

# Copy dependency manifest first for layer caching
COPY pyproject.toml ./

# Copy source needed for editable install
COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./

# Install runtime + dev deps. Dev deps are kept in the image so the same
# image can run `pytest` in CI / `uvicorn --reload` in dev.
RUN uv pip install --system ".[dev]"

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
