# Real-Time Web Traffic Anomaly Detection Dashboard

## Overview
This project implements a near real-time web traffic monitoring and anomaly detection system.
It simulates streaming web traffic, aggregates request metrics using sliding time windows, detects anomalies using statistical thresholds, and visualizes live insights using Power BI streaming datasets.

---

## Architecture
Traffic Simulator (Python)
→ Flask Ingestion API
→ Pandas Aggregation + Z-Score
→ Power BI Streaming Dataset
→ Live Dashboard & Alerts

---

## Features
- Real-time traffic simulation
- Sliding-window aggregation (requests per minute)
- Z-score–based anomaly detection
- Power BI streaming dataset integration
- Live dashboards with anomaly highlighting

---

## Technologies
- Python
- Flask
- Pandas
- Power BI Service (Streaming Dataset)

---

## Project Structure
├── app.py  
├── traffic_simulator.py  
├── requirements.txt  
├── README.md  

---

## Setup Instructions

### 1. Install Dependencies
pip install -r requirements.txt

---

### 2. Create Power BI Streaming Dataset
- Power BI Service → My Workspace
- New → Streaming Dataset → API
- Schema:

timestamp (DateTime)  
requests_per_min (Number)  
z_score (Number)  
is_anomaly (Number)  

Enable **Historic data analysis** and copy the Push URL.

---

### 3. Configure Power BI URL
Update in app.py:
POWERBI_URL = "<YOUR_POWER_BI_PUSH_URL>"

---

### 4. Run the Application

Terminal 1:
python app.py

Terminal 2:
python traffic_simulator.py

---

## Power BI Dashboard
- Line chart for live requests per minute
- Table with anomaly indicators
- Conditional formatting for anomalies
- Near real-time updates via streaming dataset

---

## Anomaly Detection Logic
- Aggregation at 1-minute granularity
- Rolling mean and standard deviation
- Z-score thresholding
- Anomaly flag when deviation exceeds threshold

---

## Design Decisions
- Numeric anomaly flag (0/1) for Power BI compatibility
- Push-based ingestion for real-time updates
- Business logic kept in Python
- Visualization handled entirely by Power BI

---

## Scalability
This solution can be extended with:
- Kafka or Event Hub
- Spark Structured Streaming
- Databricks
- Advanced ML-based anomaly detection

---

## Conclusion
This project demonstrates end-to-end implementation of real-time analytics, anomaly detection, and business visualization using modern data engineering and analytics tools.
