FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# системные зависимости
RUN apt-get update && apt-get install -y netcat-openbsd

# uv
RUN pip install uv

# зависимости сначала
COPY pyproject.toml uv.lock /app/
RUN uv sync --frozen

# код проекта
COPY . /app/

# entrypoint
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# ВАЖНО: только ОДИН CMD
CMD ["/entrypoint.sh"]