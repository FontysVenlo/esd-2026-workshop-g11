FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

WORKDIR /app

# Install dependencies
COPY pyproject.toml uv.lock ./
RUN uv sync

# Copy the server code
COPY server.py ./

CMD ["uv", "run", "server.py"]
