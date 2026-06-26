from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import main
from app.core.redis import get_redis
from app.db.base import Base
from app.db.session import get_db
from app.models.task import Task


class FakeRedis:
    def __init__(self) -> None:
        self.store: dict[str, str] = {}

    def get(self, key: str):
        return self.store.get(key)

    def setex(self, key: str, ttl: int, value: str) -> None:
        self.store[key] = value

    def delete(self, key: str) -> None:
        self.store.pop(key, None)


engine = create_engine("sqlite:///./test_tasks.db", connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)
main.init_db = lambda: None  # type: ignore[assignment]
fake_redis = FakeRedis()
main.app.dependency_overrides[get_db] = lambda: TestingSessionLocal()
main.app.dependency_overrides[get_redis] = lambda: fake_redis
client = TestClient(main.app)


def test_task_list_and_create() -> None:
    session = TestingSessionLocal()
    session.query(Task).delete()
    session.commit()
    session.add(Task(title="demo", description="hello", is_done=False))
    session.commit()
    session.close()

    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert response.json()[0]["title"] == "demo"

    created = client.post("/api/tasks", json={"title": "new", "description": "item", "is_done": True})
    assert created.status_code == 201
    assert created.json()["title"] == "new"
