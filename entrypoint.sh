#!/bin/sh

set -e

echo "Waiting for Postgres..."

while ! nc -z db 5432; do
  sleep 1
done

echo "Postgres ready"

uv run python manage.py migrate --noinput

uv run python manage.py runserver 0.0.0.0:8000