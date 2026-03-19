# 🚀 Dockerized ML Platform Service

> **FastAPI · Redis · Docker Compose**  
> A production-style containerized ML inference service demonstrating platform engineering principles: service orchestration, intelligent caching, input validation, and observability.

---

## ✨ Key Highlights

| Feature | Description |
|---|---|
| 🧠 ML Inference API | FastAPI-based prediction service with Pydantic validation |
| ⚡ Redis Caching | Avoids recomputation for repeated inputs — significant latency reduction |
| 🐳 Multi-Service Orchestration | Docker Compose manages service lifecycle and networking |
| 🛡️ Fault Tolerance | Graceful degradation when Redis is unavailable |
| 🔍 Observability-Ready | Structured logging + `/health` endpoint for load balancer / Kubernetes probes |

---

## 🏗️ Architecture
```
Client
  │
  ▼
FastAPI (port 8000)
  │
  ├──▶ Redis Cache ──▶ [Cache Hit] Return cached prediction
  │
  └──▶ ML Model ──▶ Compute prediction ──▶ Store in Redis ──▶ Return result
```

---

## ⚙️ Tech Stack

- **Runtime**: Python 3.11 (FastAPI, Pydantic, Uvicorn)
- **Caching**: Redis 7
- **Containerization**: Docker, Docker Compose v2
- **Base Image**: `python:3.11-slim` (multi-stage optimized)

---

## 📂 Project Structure
```
docker-ml-platform-service/
│
├── app/
│   ├── main.py              # FastAPI app + routes
│   ├── model.py             # ML model logic
│   └── requirements.txt     # Python dependencies
│
├── docker/
│   └── Dockerfile           # Multi-stage, non-root, layer-cache optimized
│
├── docker-compose.yml       # Multi-service orchestration
├── .dockerignore
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Docker ≥ 24.x
- Docker Compose v2

### Run the Application
```bash
docker compose up --build
```

Access the interactive API docs:
```
http://localhost:8000/docs
```

---

## 🌐 API Reference

### `GET /health`
Service health check — used by load balancers and container orchestrators.
```json
{ "status": "ok" }
```

---

### `POST /predict`
Run inference with Redis-backed caching.

**Request**
```json
{ "a": 10, "b": 5 }
```

**Response — First call (cache miss)**
```json
{ "prediction": 15, "cached": false }
```

**Response — Subsequent calls (cache hit)**
```json
{ "prediction": "15", "cached": true }
```

---

## ⚡ Engineering Decisions

### 1. Redis Caching
Repeated inference requests with identical inputs return instantly from cache — no model execution cost. Critical for high-throughput ML services.

### 2. Input Validation (Pydantic)
Schema enforcement at the API boundary. Malformed requests are rejected before hitting the model layer — protects both performance and reliability.

### 3. Fault-Tolerant Design
If Redis becomes unavailable, the service continues to function via direct model inference. Redis failure does not cascade into an API outage.

### 4. Structured Logging
Request traces, cache hit/miss events, and errors are logged consistently — enabling observability integrations (CloudWatch, SigNoz, Grafana Loki).

### 5. Health Endpoint
`/health` follows the standard probe pattern used by Kubernetes liveness/readiness checks and AWS ALB target group health checks.

---

## 🧠 Key Learnings

- Containerizing Python services with production-grade Dockerfile patterns (non-root user, layer caching, slim base image)
- Orchestrating multi-service architectures with Docker Compose
- Designing caching strategies for ML inference workloads
- Building fault-tolerant APIs with graceful degradation
- Platform engineering principles: observability, health checks, service isolation

---

## 🔭 Roadmap

- [ ] Kubernetes deployment (Helm chart + HPA for autoscaling)
- [ ] CI/CD pipeline via GitHub Actions → push to AWS ECR
- [ ] Prometheus metrics endpoint + Grafana dashboard
- [ ] Model versioning with champion/challenger A/B routing
- [ ] JWT authentication + rate limiting middleware

---

## 👩‍💻 Author

**Vrushali Rao** — Senior Technical Lead, Platform Engineering  
[![GitHub](https://img.shields.io/badge/GitHub-vrushalirao25-181717?style=flat&logo=github)](https://github.com/vrushalirao25)

---

> ⭐ If this helped you, a star goes a long way — it helps others discover practical platform engineering examples.
