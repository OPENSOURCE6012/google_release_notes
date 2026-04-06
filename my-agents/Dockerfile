FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY gcp_releasenotes_agent_app/ ./gcp_releasenotes_agent_app/

ENV PORT=8080
ENV PYTHONUNBUFFERED=1

EXPOSE 8080

CMD ["adk", "web", "/app", "--host", "0.0.0.0", "--port", "8080"]
