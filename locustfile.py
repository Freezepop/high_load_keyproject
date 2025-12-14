from locust import HttpUser, task, between
import random
import time


class LoadTestUser(HttpUser):
    wait_time = between(0.001, 0.005)

    @task
    def send_metric(self):
        self.client.post(
            "/ingest",
            json={
                "timestamp": time.time(),
                "rps": random.randint(800, 1200),
                "cpu": random.uniform(10, 90)
            }
        )
