"""Models module for the Todo application."""

# Import models to ensure they are registered with SQLModel
from .user import User, UserCreate, UserLogin, UserRead, Token
from .task import Task

# Update forward references after all models are defined
Task.update_forward_refs()

__all__ = ["User", "Task", "UserCreate", "UserLogin", "UserRead", "Token"]