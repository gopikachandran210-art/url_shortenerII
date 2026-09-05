FROM python:3.13-slim

WORKDIR /app

# Install uv
RUN pip install --no-cache-dir uv

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Copy application source before installing the project
COPY src ./src
COPY run.py .

# Install dependencies
RUN uv sync --frozen --no-dev

# Make src layout importable
ENV PYTHONPATH=/app/src

EXPOSE 8000

CMD ["uv", "run", "gunicorn", "run:app", "-k", "uvicorn.workers.UvicornWorker", "--bind", "0.0.0.0:8000"]