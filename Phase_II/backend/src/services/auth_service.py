from fastapi import HTTPException, status
from sqlmodel import Session
from typing import Optional

from src.models.user import UserCreate, UserLogin, User
from src.dependencies.utils import create_access_token, get_password_hash, verify_password


class AuthService:
    def __init__(self, session: Session):
        self.session = session

    def register_user(self, user_create: UserCreate) -> User:
        """
        Register a new user with hashed password.
        Raises HTTPException if email already exists.
        """
        existing_user = self.session.query(User).filter(User.email == user_create.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        hashed_password = get_password_hash(user_create.password)
        user = User(
            username=user_create.username,
            email=user_create.email,
            hashed_password=hashed_password
        )
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def authenticate_user(self, user_login: UserLogin) -> Optional[User]:
        """
        Authenticate a user by email and password.
        Returns User object if credentials are correct.
        Raises HTTPException if authentication fails.
        """
        user = self.session.query(User).filter(User.email == user_login.email).first()
        if not user or not verify_password(user_login.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        return user

    def create_user_access_token(self, user: User) -> str:
        """
        Creates a JWT access token for the given user.
        """
        return create_access_token(subject=user.email)
