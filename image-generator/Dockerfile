FROM python:3.11
WORKDIR /app
# Note: This will require heavier dependencies (torch/diffusers) for local gen
RUN pip install fastapi uvicorn \
    opentelemetry-distro \
    opentelemetry-exporter-otlp
RUN opentelemetry-bootstrap -a install
COPY . .
CMD ["opentelemetry-instrument", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8009"]
