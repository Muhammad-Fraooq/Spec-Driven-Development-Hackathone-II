from fastapi import APIRouter, Depends, HTTPException, Path
from sqlmodel import Session, SQLModel

from ..database.session import get_session
from ..models.user import User  # Assuming User model is available for authentication
from ..services.task_service import TaskService


# Define Schemas for request/response
class TaskCreate(SQLModel):
    title: str
    description: str | None = None


class TaskRead(SQLModel):
    id: int
    title: str
    description: str | None = None
    completed: bool
    user_id: int  # Assuming user_id is part of the response


class TaskUpdate(SQLModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None


router = APIRouter(prefix="/api", tags=["tasks"])


# Dependency to get current user (dummy for now, will be replaced by actual auth)
def get_current_user(user_id: int = Path(...)) -> User:
    # In a real application, this would involve token verification and fetching user from DB
    # For now, return a dummy user. Assume user with ID 1 exists.
    # In a real implementation, we'd verify that the authenticated user matches the user_id
    return User(id=user_id, username="dummyuser", email="dummy@example.com", hashed_password="dummy")


@router.post("/{user_id}/tasks", response_model=TaskRead)
def create_task_endpoint(
    user_id: int,
    task_create: TaskCreate, 
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    task_service = TaskService(session)
    task = task_service.create_task(user=current_user, title=task_create.title, description=task_create.description)
    return task


@router.get("/{user_id}/tasks", response_model=list[TaskRead])
def get_tasks_endpoint(
    user_id: int, 
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    task_service = TaskService(session)
    tasks = task_service.get_tasks(user=current_user)
    return tasks


@router.get("/{user_id}/tasks/{id}", response_model=TaskRead)
def get_task_endpoint(
    user_id: int,
    id: int, 
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    task_service = TaskService(session)
    task = task_service.get_task(user=current_user, task_id=id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{user_id}/tasks/{id}", response_model=TaskRead)
def update_task_endpoint(
    user_id: int,
    id: int,
    task_update: TaskUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    task_service = TaskService(session)
    task = task_service.update_task(user=current_user, task_id=id, **task_update.model_dump(exclude_unset=True))
    if not task:
        raise HTTPException(status_code=404, detail="Task not found or not owned by user")
    return task


@router.delete("/{user_id}/tasks/{id}", status_code=204)
def delete_task_endpoint(
    user_id: int,
    id: int,
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    task_service = TaskService(session)
    if not task_service.delete_task(user=current_user, task_id=id):
        raise HTTPException(status_code=404, detail="Task not found or not owned by user")
    return


@router.patch("/{user_id}/tasks/{id}/complete", response_model=TaskRead)
def toggle_task_completion_endpoint(
    user_id: int,
    id: int,
    current_user: User = Depends(get_current_user), 
    session: Session = Depends(get_session)
):
    task_service = TaskService(session)
    task = task_service.get_task(user=current_user, task_id=id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    # Toggle the completion status
    task.completed = not task.completed
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
