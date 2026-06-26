from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services.task_service import create_task, delete_task, get_task, list_tasks, seed_tasks, update_task

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/tasks", response_model=list[TaskRead])
def read_tasks(db: Session = Depends(get_db)) -> list[TaskRead]:
    tasks = list_tasks(db)
    return [TaskRead.model_validate(task) for task in tasks]


@router.post("/tasks", response_model=TaskRead, status_code=201)
def add_task(payload: TaskCreate, db: Session = Depends(get_db)) -> TaskRead:
    return create_task(db, payload)


@router.post("/tasks/seed", response_model=list[TaskRead])
def init_demo_tasks(db: Session = Depends(get_db)) -> list[TaskRead]:
    tasks = seed_tasks(db, force=False)
    return [TaskRead.model_validate(task) for task in tasks]


@router.put("/tasks/{task_id}", response_model=TaskRead)
def edit_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)) -> TaskRead:
    task = get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return update_task(db, task, payload)


@router.delete("/tasks/{task_id}", status_code=204)
def remove_task(task_id: int, db: Session = Depends(get_db)) -> None:
    task = get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    delete_task(db, task)
