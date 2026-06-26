from sqlalchemy.orm import Session

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

DEMO_TASKS = [
    TaskCreate(title="认识 Vue 组件", description="理解父子组件、props 和事件通信", is_done=False),
    TaskCreate(title="练习 v-model", description="用表单完成双向绑定示例", is_done=True),
    TaskCreate(title="学习接口请求", description="通过 FastAPI 接口加载并保存任务", is_done=False),
]


def list_tasks(db: Session) -> list[Task]:
    return db.query(Task).order_by(Task.id.desc()).all()


def get_task(db: Session, task_id: int) -> Task | None:
    return db.query(Task).filter(Task.id == task_id).first()


def create_task(db: Session, payload: TaskCreate) -> Task:
    task = Task(**payload.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def seed_tasks(db: Session, force: bool = False) -> list[Task]:
    if force:
        db.query(Task).delete()
        db.commit()
    elif db.query(Task).count() > 0:
        return list_tasks(db)

    created_tasks = []
    for payload in DEMO_TASKS:
        task = Task(**payload.model_dump())
        db.add(task)
        created_tasks.append(task)
    db.commit()
    for task in created_tasks:
        db.refresh(task)
    return created_tasks


def update_task(db: Session, task: Task, payload: TaskUpdate) -> Task:
    data = payload.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()
