# Travel Price Prediction System (MLOps Project)

## Overview

This project predicts travel prices using Machine Learning.
It is deployed using **FastAPI + Docker + Kubernetes + Streamlit**.

---

## Tech Stack

* Python
* FastAPI
* Streamlit
* Docker
* Kubernetes (Minikube)

---

## Prerequisites

Make sure you have installed:

* Docker Desktop
* Minikube
* kubectl

---

## Steps to Run the Project

### 1️. Clone Repository

```bash
git clone <your-repo-link>
cd Major_Project
```

---

### 2️. Start Docker

Open Docker Desktop and ensure it is running.

---

### 3️. Start Minikube

```bash
minikube start --driver=docker
```

---

### 4️. Build Docker Images

```bash
docker build -t travel-api -f backend/Dockerfile .
docker build -t travel-ui -f frontend/Dockerfile.ui .
```

---

### 5️. Load Images into Minikube

```bash
minikube image load travel-api
minikube image load travel-ui
```

---

### 6️. Deploy to Kubernetes

```bash
kubectl apply -f kubernetes/
```

---

### 7️. Access Application

```bash
minikube service travel-ui-service
```

---

## Architecture

User → Streamlit UI → FastAPI → ML Model

---

## Features

* Travel price prediction
* Interactive UI
* Scalable deployment using Kubernetes

---

## 👨‍💻 Author

Soma Vignesh Sivakumar