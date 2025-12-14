import requests
import random
import time

URL = "http://localhost:8000/metric"

while True:
    data = {
        "device_id": "device_1",
        "metric_type": "cpu",
        "value": random.uniform(20, 90)
    }
    requests.post(URL, json=data)
    time.sleep(1)

