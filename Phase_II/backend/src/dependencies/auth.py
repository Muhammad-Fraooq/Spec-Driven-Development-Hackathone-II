from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import Session, select

from src.database.session import get_session
from src.dependencies.utils import decode_access_token
from src.models.user import User

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    session: Session = Depends(get_session),
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = decode_access_token(token)
    if not payload:
        raise credentials_exception

    user_id = payload.get("sub")
    if not user_id:
        raise credentials_exception

    statement = select(User).where(User.id == int(user_id))
    user = session.exec(statement).first()

    if not user or not user.is_active:
        raise credentials_exception

    return user








# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from sqlmodel import Session

# from src.database.session import get_session
# from src.dependencies.utils import decode_access_token
# from src.models.user import User

# # OAuth2PasswordBearer is used for handling token-based authentication (JWT in our case)
# # The tokenUrl specifies the URL where the client can obtain a token.
# # This doesn't implement the /token endpoint itself, but informs FastAPI
# # where the client *should* get the token.
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


# def get_current_user(session: Session = Depends(get_session), token: str = Depends(oauth2_scheme)) -> User:
#     """Dependency to get the current authenticated user.
#     Validates the JWT token and fetches the user from the database.
#     Raises HTTPException for invalid or expired tokens, or if the user is not found.
#     """
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     payload = decode_access_token(token)
#     if payload is None:
#         raise credentials_exception

#     user_email: str = payload.get("sub")
#     if user_email is None:
#         raise credentials_exception

#     user = session.query(User).filter(User.email == user_email).first()
#     if user is None:
#         raise credentials_exception

#     return user
