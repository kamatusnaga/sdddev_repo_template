FROM python:3.11-slim AS base

WORKDIR /app

COPY pyproject.toml ./
RUN pip install --no-cache-dir -e ".[dev]" 2>/dev/null || pip install --no-cache-dir .

COPY . .

# --- dev stage ---
FROM base AS dev

RUN pip install --no-cache-dir -e ".[dev]"

EXPOSE 8000

CMD ["python", "-m", "src.app"]

# --- test stage ---
FROM base AS test

RUN pip install --no-cache-dir -e ".[dev]"

CMD ["pytest", "-v"]

# --- prod stage ---
FROM base AS prod

RUN pip install --no-cache-dir .

EXPOSE 8000

CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]
