FROM python:3.12-slim

RUN apt-get update && apt-get install -y tmux asciinema && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir pytest==8.4.1

WORKDIR /app

COPY access.log /app/access.log
