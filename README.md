# Built as a project to learn K8s, Docker, Python and Git

# Task API

A FastAPI application containerized with Docker and deployed to Kubernetes.

## 🚀 Tech Stack

- FastAPI
- Docker
- Kubernetes (Docker Desktop)
- Git + GitHub

---

## 📦 Run Locally (Without Kubernetes)

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Visit:
http://localhost:8000

---

## 🐳 Build Docker Image

```bash
docker build -t task-api:1.0 .
```

---

## ☸️ Deploy to Kubernetes

Apply manifests:

```bash
kubectl apply -f k8s/
```

Check pods:

```bash
kubectl get pods
```

Check services:

```bash
kubectl get svc
```

Access via NodePort:
http://localhost:30007

---

## 🔄 Update Workflow

After code changes:

```bash
docker build -t task-api:1.0 .
kubectl rollout restart deployment task-api
```

---

## 📁 Project Structure

```
task-api/
│
├── app/
│   ├── main.py
│   └── __init__.py
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── Dockerfile
├── requirements.txt
└── README.md
```