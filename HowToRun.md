# 🚀 How to Launch the FitMind AI Clinic

Follow these instructions to deploy the 10-agent clinical ecosystem using Docker.

## 📋 Prerequisites

1.  **Docker Desktop**: Required (Includes Docker Compose).
2.  **Anthropic API Key**: Required for the agent reasoning engine (Claude 3.5 Sonnet).
3.  **Minimum RAM**: 8GB recommended (12 services run in parallel).

## 🛠️ Step 1: Configuration

1.  **Initialize Environment Variables**:
    ```bash
    cp .env.example .env
    ```
2.  **Add Your Key**:
    Open `.env` and paste your `ANTHROPIC_API_KEY`.

## 🏗️ Step 2: Launch the Infrastructure

Run the following command to build and start all 12 containers (10 Agents + Gateway + UI):

```bash
docker-compose up --build -d
```

> [!NOTE]
> The first build may take 3-5 minutes as it installs heavy dependencies like OpenCV for the Vision AI.

## 🩺 Step 3: Verify Clinical Nodes

Check the health of the clinical chain:
- **Orchestrator Gateway**: `http://localhost:8000/docs`
- **Clinical UI Dashboard**: `http://localhost:3000`
- **PostgreSQL (pgvector)**: `localhost:5432`

## 🧪 Diagnostic Commands

### View Live Consultation Logs
```bash
docker-compose logs -f orchestrator
```

### Check a Specific Specialist
```bash
docker-compose logs -f workout-agent
```

### Restart the Clinic
```bash
docker-compose down && docker-compose up -d
```

## 📑 Accessing Generated Booklets

Generated clinical journals are stored within the `booklet-generator` container. To extract a report:
```bash
docker-compose cp booklet-generator:/app/Clinical_Report_PATIENT-001.md ./
```

---
**Standard Operating Procedure #772-X**
