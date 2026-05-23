from fastapi.testclient import TestClient

from app.main import PROJECT_NAME, VERSION, app


client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"ok": True, "service": PROJECT_NAME}


def test_version() -> None:
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {"name": PROJECT_NAME, "version": VERSION}
