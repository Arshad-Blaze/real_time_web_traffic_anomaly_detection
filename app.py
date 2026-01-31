from flask import Flask, request
import pandas as pd
import requests

app = Flask(__name__)
data = []

WINDOW_SIZE = 10
Z_THRESHOLD = 2.5
POWERBI_URL = "https://api.powerbi.com/beta/950af411-a869-4fdb-be85-926dbabe3c4f/datasets/20b85b79-de99-43b4-b13e-bd7804963362/rows?&key=yB3EBLi%2BiYF2DSi13XaQ1sFpL%2FjZpOQApeIoMchakmT5YVUcU053vnpY8dL2Yxtezt27HyrzAOmtROGaKtjZjQ%3D%3D"

last_pushed_minute = None

def push_to_powerbi(payload):
    r = requests.post(POWERBI_URL, json=[payload])
    if r.status_code != 200:
        print("❌ Power BI push failed:", r.text)
    else:
        print("✅ Pushed to Power BI:", payload)

def compute_and_push_metrics():
    df = pd.DataFrame(data)
    if df.empty:
        return

    df.set_index("timestamp", inplace=True)
    rpm = df["requests"].resample("1min").sum()

    rolling_mean = rpm.rolling(WINDOW_SIZE).mean()
    rolling_std = rpm.rolling(WINDOW_SIZE).std()

    z_score = (rpm - rolling_mean) / rolling_std
    anomalies = abs(z_score) > Z_THRESHOLD

    result = pd.DataFrame({
        "timestamp": rpm.index,
        "requests_per_min": rpm.values,
        "z_score": z_score.values,
        "is_anomaly": anomalies.astype(int)
    }).fillna(0)

    latest = result.iloc[-1]

    push_to_powerbi({
        "timestamp": latest["timestamp"].isoformat(),
        "requests_per_min": float(latest["requests_per_min"]),
        "z_score": float(latest["z_score"]),
        "is_anomaly": int(latest["is_anomaly"])
    })

@app.route("/ingest", methods=["POST"])
def ingest():
    global last_pushed_minute

    payload = request.json
    ts = pd.to_datetime(payload["timestamp"])

    data.append({
        "timestamp": ts,
        "requests": payload["requests"]
    })

    if len(data) > 5000:
        data.pop(0)

    current_minute = ts.floor("min")

    if last_pushed_minute is None or current_minute > last_pushed_minute:
        last_pushed_minute = current_minute
        compute_and_push_metrics()

    print(f"📥 Ingested event | requests={payload['requests']}")
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(debug=True)
