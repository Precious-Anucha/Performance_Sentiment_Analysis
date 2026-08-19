FROM python:3.11-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /build

COPY requirements.txt ./
RUN python -m pip install --upgrade pip && \
    python -m pip install --prefix=/install -r requirements.txt

FROM python:3.11-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=9091 \
    PYTHONPATH=/app

RUN groupadd --system app && useradd --system --gid app app

WORKDIR /app

COPY --from=builder /install /usr/local
COPY Functions/ ./Functions/

RUN chown -R app:app /app

USER app

EXPOSE 9091

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:9091/health', timeout=5).read()" || exit 1

CMD ["python", "-m", "uvicorn", "Functions.main:app", "--host", "0.0.0.0", "--port", "9091"]
