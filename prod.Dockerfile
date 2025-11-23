FROM python:3.13-slim AS builder

ENV PATH="/opt/venv/bin:$PATH"

WORKDIR /app

COPY requirements-prod.txt .

RUN  pip install --no-compile --root-user-action=ignore uv && \
     uv venv /opt/venv &&  \
     uv pip install --no-cache-dir -r requirements-prod.txt

FROM python:3.13-slim

WORKDIR /app

ARG UID=1000
ARG GID=1000

ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN groupadd -g $GID app &&  \
    useradd -u $UID -g $GID -s /bin/bash -m app

COPY --chown=app:app --from=builder /opt/venv /opt/venv

USER app

COPY --chown=app:app . .

ENTRYPOINT ["python3", "-m", "bot"]