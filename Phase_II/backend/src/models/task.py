from typing import TYPE_CHECKING, Optional

from sqlmodel import Field, Relationship

from .base import BaseModel

if TYPE_CHECKING:
    from .user import User  # pragma: no cover


class Task(BaseModel, table=True):
    title: str
    description: str | None = None
    completed: bool = Field(default=False)

    user_id: int | None = Field(default=None, foreign_key="users.id")
    user: Optional["User"] = Relationship(back_populates="tasks")
