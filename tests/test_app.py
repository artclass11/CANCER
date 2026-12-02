from fastapi.testclient import TestClient

from cancer_atlas.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/healthz")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_home_page_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "CANCER Research Atlas" in response.text
