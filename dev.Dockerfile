FROM python:3.13-slim AS builder

ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /app

COPY requirements-dev.txt .

RUN  pip install --no-compile --root-user-action=ignore uv && \
     uv venv /opt/venv &&  \
     uv pip install --no-cache-dir -r requirements-dev.txt

ENTRYPOINT ["python3", "-m", "bot"]