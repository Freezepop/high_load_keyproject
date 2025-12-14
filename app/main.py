import time
from fastapi import FastAPI
from pydantic import BaseModel
from prometheus_client import make_asgi_app

from app.analytics import RollingAnalytics
from app.metrics import (
    REQUEST_COUNT,
    ANOMALY_COUNT,
    REQUEST_LATENCY
)

app = FastAPI(title="High Load AI-like Service")


analytics = RollingAnalytics()


metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)


class Metric(BaseModel):
    timestamp: float
    rps: float
    cpu: float


@app.post("/ingest")
def ingest_metric(metric: Metric):
    start_time = time.time()

    analytics.add(metric.rps)
    is_anomaly = analytics.is_anomaly(metric.rps)

    REQUEST_COUNT.inc()
    if is_anomaly:
        ANOMALY_COUNT.inc()

    REQUEST_LATENCY.observe(time.time() - start_time)

    return {
        "rolling_average": analytics.rolling_average(),
        "anomaly": is_anomaly
    }


@app.get("/analyze")
def analyze():
    return {
        "rolling_average": analytics.rolling_average()
    }
