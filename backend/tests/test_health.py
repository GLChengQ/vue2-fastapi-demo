from fastapi.testclient import TestClient

import main

main.init_db = lambda: None  # type: ignore[assignment]
client = TestClient(main.app)


def test_health() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
