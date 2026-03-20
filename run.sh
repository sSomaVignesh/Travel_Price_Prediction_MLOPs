minikube start --driver=docker
docker build -t travel-api -f backend/Dockerfile .
docker build -t travel-ui -f frontend/Dockerfile.ui .
minikube image load travel-api
minikube image load travel-ui
kubectl apply -f kubernetes/
minikube service travel-ui-service