from fastapi.testclient import TestClient

from apps.api.app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"


def test_overview_metrics() -> None:
    response = client.get("/metrics/overview")
    assert response.status_code == 200
    payload = response.json()
    assert payload["total_students"] == 224
    assert payload["released_modules"] == 4
    assert payload["released_contents"] == 23


def test_module_detail() -> None:
    response = client.get("/metrics/modules/1")
    assert response.status_code == 200
    payload = response.json()
    assert payload["module_id"] == "1"
    assert payload["content_count"] == 3


def test_students_endpoint_filters() -> None:
    response = client.get("/students", params={"area": "eCargo"})
    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 24


def test_sync_run_mock() -> None:
    response = client.post("/sync/run")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "completed"
    assert payload["records_processed"] > 0


def test_heatmap_metrics() -> None:
    response = client.get("/metrics/heatmap")
    assert response.status_code == 200
    payload = response.json()
    assert len(payload["contents"]) == 23
    assert len(payload["rows"]) == 10
