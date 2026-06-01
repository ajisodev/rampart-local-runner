FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPYCACHEPREFIX=/tmp/pycache
ENV HOME=/tmp/rampart-home

WORKDIR /tests

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        build-essential \
        cargo \
        rustc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

CMD ["pytest", "-v"]
