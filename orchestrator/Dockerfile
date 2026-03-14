FROM python:3.11
WORKDIR /app
RUN pip install fastapi uvicorn requests pydantic langgraph langchain langchain-anthropic \
    opentelemetry-distro \
    opentelemetry-exporter-otlp
RUN opentelemetry-bootstrap -a install
COPY . .
CMD ["opentelemetry-instrument", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
