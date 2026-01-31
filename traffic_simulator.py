import time
import random
from datetime import datetime, timezone
import requests

API_ENDPOINT = "http://localhost:5000/ingest"

print("🚦 Traffic Simulator Started")

while True:
    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "requests": random.choice(
            [random.randint(80, 120)] * 8 +
            [random.randint(300, 400)] +
            [random.randint(5, 20)]
        )
    }

    try:
        r = requests.post(API_ENDPOINT, json=event)
        print(f"📤 Sent event | status={r.status_code} | requests={event['requests']}")
    except Exception as e:
        print("❌ Failed to send event:", e)

    time.sleep(1)
