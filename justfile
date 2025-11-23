#!/usr/bin/env just --justfile


# prepare settings
prepare:
    cp dist.env .env

# build dev containers
build:
    docker-compose -f ./docker-compose-dev.yaml up -d --build

# build prod containers
build-prod:
    docker-compose -f ./docker-compose-prod.yaml up -d --build

# run alembic migrations
migrate:
    docker exec -it bot alembic upgrade head

# run static linter
lint:
    docker exec -it bot ruff check

# ruff with --fix flag
fix:
    docker exec -it bot ruff check --fix
