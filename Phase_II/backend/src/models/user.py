from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship, SQLModel
from pydantic import BaseModel as PydanticBaseModel

from .base import BaseModel

if TYPE_CHECKING:
    from .task import Task


# =========================
# Database Model
# =========================
class User(BaseModel, table=True): 
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True, nullable=False)
    email: str = Field(unique=True, index=True, nullable=False)
    hashed_password: str = Field(nullable=False)
    is_active: bool = Field(default=True)

    tasks: list["Task"] = Relationship(back_populates="user")


# =========================
# Schemas
# =========================
class UserCreate(SQLModel):
    username: str
    email: str
    password: str = Field(..., max_length=72)


class UserRead(SQLModel):
    id: int
    username: str
    email: str
    is_active: bool


class UserLogin(SQLModel):
    email: str
    password: str


class Token(PydanticBaseModel):
    access_token: str
    token_type: str
