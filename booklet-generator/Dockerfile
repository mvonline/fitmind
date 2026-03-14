FROM python:3.11
WORKDIR /app
# Note: In phase 3, this will need reportlab/python-docx
RUN pip install fastapi uvicorn requests \
    opentelemetry-distro \
    opentelemetry-exporter-otlp
RUN opentelemetry-bootstrap -a install
COPY . .
CMD ["opentelemetry-instrument", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8008"]
