from sqlmodel import Session, select

from ..models.task import Task
from ..models.user import User


class TaskService:
    def __init__(self, session: Session):
        self.session = session

    def create_task(self, user: User, title: str, description: str | None = None) -> Task:
        task = Task(title=title, description=description, user_id=user.id)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def get_tasks(self, user: User) -> list[Task]:
        statement = select(Task).where(Task.user_id == user.id)
        return self.session.exec(statement).all()

    def get_task(self, user: User, task_id: int) -> Task | None:
        statement = select(Task).where(Task.id == task_id, Task.user_id == user.id)
        return self.session.exec(statement).first()

    def update_task(
        self,
        user: User,
        task_id: int,
        title: str | None = None,
        description: str | None = None,
        completed: bool | None = None,
    ) -> Task | None:
        task = self.get_task(user, task_id)
        if not task:
            return None
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if completed is not None:
            task.completed = completed
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def delete_task(self, user: User, task_id: int) -> bool:
        task = self.get_task(user, task_id)
        if not task:
            return False
        self.session.delete(task)
        self.session.commit()
        return True
