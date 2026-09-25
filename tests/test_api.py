from fastapi.testclient import TestClient

from llm_observability_dashboard.api import get_collector
from llm_observability_dashboard.main import app
from llm_observability_dashboard.metrics import MetricsCollector

app.dependency_overrides[get_collector] = lambda: MetricsCollector(":memory:")

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_latency():
    response = client.get("/api/latency")
    assert response.status_code == 200
    assert response.json() == {"latency": 0.5}


def test_tokens():
    response = client.get("/api/tokens")
    assert response.status_code == 200
    assert response.json() == {"tokens_per_second": 100.0}


def test_vram():
    response = client.get("/api/vram")
    assert response.status_code == 200
    assert response.json() == {"vram_usage": 80.0}


def test_compare():
    response = client.get("/api/compare")
    assert response.status_code == 200
    assert response.json() == {"model_comparison": {"model1": 1.0, "model2": 2.0}}


def test_plotly_chart():
    response = client.get("/plotly")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Plotly" in response.text


def test_static_dashboard_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
