from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.database.session import get_session
from src.models.user import UserCreate, UserLogin, UserRead, Token
from src.services.auth_service import AuthService

router = APIRouter(tags=["Auth"])


@router.post(
    "/register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user_create: UserCreate,
    session: Session = Depends(get_session),
):
    auth_service = AuthService(session)
    user = auth_service.register_user(user_create)
    return user


@router.post(
    "/login",
    response_model=Token,
    status_code=status.HTTP_200_OK,
)
def login_for_access_token(
    user_login: UserLogin,
    session: Session = Depends(get_session),
):
    auth_service = AuthService(session)
    user = auth_service.authenticate_user(user_login)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = auth_service.create_user_access_token(user)

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }





# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlmodel import Session
# from src.database.session import get_session
# from src.models.user import UserCreate, UserLogin, UserRead
# from src.services.auth_service import AuthService
# from src.config.setting import Settings 

# router = APIRouter(prefix="/auth", tags=["Auth"])


# @router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
# def register_user(user_create: UserCreate, session: Session = Depends(get_session)):
#     """Register a new user."""
#     auth_service = AuthService(session)
#     try:
#         user = auth_service.register_user(user_create)
#         return UserRead(id=user.id, email=user.email, is_active=True)
#     except HTTPException as e:
#         raise e


# @router.post("/token/login", status_code=status.HTTP_200_OK)
# def login_for_access_token(user_login: UserLogin, session: Session = Depends(get_session)):
#     """Login user and return access token."""
#     auth_service = AuthService(session)
#     user = auth_service.authenticate_user(user_login)
#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Incorrect username or password",
#             headers={"WWW-Authenticate": "Bearer"},
#         )
#     access_token = auth_service.create_user_access_token(user)
#     return {"access_token": access_token, "token_type": "bearer"}
