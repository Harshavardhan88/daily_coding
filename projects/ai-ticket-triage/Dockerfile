FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    useradd --no-create-home --uid 10001 appuser && mkdir /data && chown appuser /data
COPY app.py .
ENV TRIAGE_DB=/data/triage.db
USER appuser
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
