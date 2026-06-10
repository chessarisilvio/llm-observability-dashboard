from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def read_health():
    return {"status": "healthy"}

@app.get("/metrics")
def read_metrics():
    return {"metrics": {}}