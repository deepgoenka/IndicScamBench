
FROM python:3.11-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock ./

ENV UV_PROJECT_ENVIRONMENT=/app/.venv
ENV PATH="/app/.venv/bin:$PATH"

# Install dependencies first
RUN uv sync --frozen --no-dev --no-install-project

# Copy the project source code
COPY . .

# Install the IndicScamBench package
RUN uv sync --frozen --no-dev

CMD ["python", "--version"]
