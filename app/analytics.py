from collections import deque
import math
import threading

WINDOW_SIZE = 50


class RollingAnalytics:
    def __init__(self):
        self.values = deque(maxlen=WINDOW_SIZE)
        self.lock = threading.Lock()

    def add(self, value: float):
        with self.lock:
            self.values.append(value)

    def rolling_average(self) -> float:
        with self.lock:
            if not self.values:
                return 0.0
            return sum(self.values) / len(self.values)

    def z_score(self, value: float) -> float:
        with self.lock:
            if len(self.values) < 2:
                return 0.0

            mean = sum(self.values) / len(self.values)
            variance = sum((x - mean) ** 2 for x in self.values) / len(self.values)
            std = math.sqrt(variance)

            if std == 0:
                return 0.0

            return abs(value - mean) / std

    def is_anomaly(self, value: float, threshold: float = 2.0) -> bool:
        return self.z_score(value) > threshold
