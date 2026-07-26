"""
FinancialViz test_server.py — automated tests for API performance and efficiency.
"""

import time
import pytest
from server import app, get_df, model

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def sub_test_latency(client, endpoint, max_latency_sec=0.5):
    """Helper to assert that an endpoint responds within an efficient timeframe."""
    start = time.perf_counter()
    response = client.get(endpoint)
    duration = time.perf_counter() - start
    
    assert response.status_code == 200
    assert duration < max_latency_sec, f"{endpoint} took {duration:.4f}s (exceeded limit of {max_latency_sec}s)"
    return response.json

def test_status_endpoint(client):
    data = sub_test_latency(client, "/api/status", max_latency_sec=0.1)
    assert "status" in data
    assert "model" in data

def test_dashboard_efficiency_and_payload(client):
    """Ensures dashboard payload is complete and loads efficiently in a single request."""
    data = sub_test_latency(client, "/api/dashboard", max_latency_sec=45.0)
    assert "snapshot" in data
    assert "mds" in data
    assert "features" in data
    assert len(data["snapshot"]) > 0

def test_candlestick_latency(client):
    sub_test_latency(client, "/api/candlestick?ticker=AAPL&limit=120", max_latency_sec=0.2)

def test_elbow_latency(client):
    sub_test_latency(client, "/api/elbow", max_latency_sec=0.3)

def test_correlation_latency(client):
    sub_test_latency(client, "/api/correlation", max_latency_sec=0.4)

def test_model_metrics_validity():
    """Validates that evaluation metrics calculate successfully and return proper bounds."""
    df = get_df()
    from metrics import evaluate_classifier
    metrics = evaluate_classifier(model, df)
    
    assert "error" not in metrics, metrics.get("error")
    assert 0.0 <= metrics["accuracy"] <= 1.0
    assert 0.0 <= metrics["precision"] <= 1.0
    assert 0.0 <= metrics["recall"] <= 1.0
    assert metrics["support"] > 0