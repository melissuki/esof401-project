# ESOF401 Final Project: From Code to Production

![CI](https://github.com/melissuki/esof401-project/actions/workflows/ci.yml/badge.svg)

Student: Melis Su Kaya - 20222022421

A small Notes API (Flask) that is packaged with Docker, monitored with
Prometheus and Grafana, and built by a GitHub Actions pipeline.

## Application
| Endpoint | Method | Description |
|---|---|---|
| /health | GET | Health status |
| /notes | GET / POST | List or add notes |
| /error | GET | Simulated 500 error (for demo) |
| /slow | GET | Simulated slow request (2 s) |
| /metrics | GET | Prometheus metrics |

Logs are written to stdout in structured JSON format (info, warning, error).

## Run everything
Requirements: Docker Desktop.

    docker compose up --build -d

| Service | URL |
|---|---|
| App | http://localhost:8000 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 (default admin / admin) |

Optional: set `GRAFANA_USER` and `GRAFANA_PASSWORD` environment variables
to override the default credentials. No secrets are stored in this repository.

## Generate traffic

    for i in {1..30}; do curl -s localhost:8000/health > /dev/null; done
    for i in {1..5}; do curl -s localhost:8000/error > /dev/null; done
    curl -s localhost:8000/slow > /dev/null

## Run tests

    pip install -r requirements.txt
    pytest

## Architecture

Developer -> GitHub -> GitHub Actions (test, build, smoke test, push to GHCR)

docker compose: app (Flask :8000) <- Prometheus (:9090, scrapes /metrics every 5s) <- Grafana (:3000, provisioned dashboard)

## Tools used
- Packaging: Docker + Docker Compose
- CI/CD: GitHub Actions (+ GHCR)
- Monitoring: Prometheus + Grafana