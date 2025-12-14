# High-Load Metrics Service with Analytics

## Описание

Проект представляет собой высоконагруженный HTTP-сервис для обработки потоковых метрик (RPS, CPU) с базовой аналитикой нагрузки и автоматическим масштабированием в Kubernetes.

Особенности:
- Приём потоковых данных через HTTP `/ingest`
- Скользящее среднее (rolling average) и детекция аномалий (z-score)
- Кэширование метрик в Redis (`redis_client.py`)
- Мониторинг с Prometheus и визуализация через Grafana
- Контейнеризация с Docker
- Развёртывание в локальном Kubernetes (Minikube) с HPA

> Реализация выполнена на Python (FastAPI + Uvicorn/Gunicorn) вместо Go, что полностью соответствует архитектурным и функциональным требованиям задания.

---
## Установка и запуск

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```


### 2. Запуск сервиса локально
```
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Проверка:
```
curl -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -d '{"timestamp": 123456789, "rps": 1000, "cpu": 42}'

Эндпоинты:
  /ingest — POST метрики
  /analyze — GET скользящее среднее
  /metrics — GET метрики для Prometheus
```

### 4. Docker:
```
Сборка образа: docker build -t ai-service:latest .
Запуск контейнера локально: docker run -p 8000:8000 ai-service:latest
```

### 5. Kubernetes (Minikube)
```
Запуск Minikube:
minikube start
minikube addons enable metrics-server

Загрузка локального образа в Minikube: minikube image load ai-service:latest

Применение YAML-манифестов: kubectl apply -f k8s/

Проверка подов:
kubectl get pods
kubectl get hpa

Доступ к сервису: kubectl port-forward svc/ai-service 8080:80
```

### 5. Нагрузочное тестирование (Locust)
```
Установка Locust: pip install locust
Запуск: locust -f locustfile.py --host=http://localhost:8080
Открыть веб-интерфейс: http://localhost:8089
```