from fastapi import FastAPI
from sqlalchemy import text
from app.db import engine

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/metric")
def insert_metric(metric: dict):
    with engine.begin() as conn:
        conn.execute(
            text("""
                INSERT INTO metrics (time, device_id, metric_type, value)
                VALUES (now(), :device_id, :metric_type, :value)
            """),
            metric
        )
    return {"message": "inserted"}
