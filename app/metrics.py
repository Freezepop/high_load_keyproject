from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests"
)

ANOMALY_COUNT = Counter(
    "anomalies_total",
    "Total detected anomalies"
)

REQUEST_LATENCY = Histogram(
    "request_latency_seconds",
    "HTTP request latency"
)
