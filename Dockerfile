ARG REPOSITORY_URL
FROM ${REPOSITORY_URL}/base/python:3.11.9-slim

ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

WORKDIR /app/
COPY ./requirements.txt .

RUN apt-get update && \
    apt-get install -y --no-install-recommends git && \
    pip install --no-cache-dir -r requirements.txt && \
    apt-get purge -y --auto-remove git && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

COPY ./ .

ENV PATH="/home/sda/.local/bin:$PATH"
