from datetime import datetime, timedelta, timezone
from typing import Any, Optional, Union
from jose import JWTError, jwt
from passlib.context import CryptContext
import bcrypt
from src.config.setting import get_settings

# Load settings
settings = get_settings()

# =========================
# Password Handling
# =========================
BCRYPT_MAX_BYTES = 72

def get_password_hash(password: str) -> str:
    """
    Hash a password using bcrypt with truncation to 72 bytes.
    """
    # Ensure we're working with a string and truncate to max allowed length
    password_str = str(password)
    password_truncated = password_str[:BCRYPT_MAX_BYTES]
    
    # Encode to bytes for bcrypt (which expects bytes)
    password_bytes = password_truncated.encode('utf-8')
    
    # Generate salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    
    # Return as string
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against its hash.
    """
    # Ensure we're working with strings and truncate to max allowed length
    plain_str = str(plain_password)
    plain_truncated = plain_str[:BCRYPT_MAX_BYTES]
    
    # Encode to bytes for bcrypt verification
    plain_bytes = plain_truncated.encode('utf-8')
    hashed_bytes = hashed_password.encode('utf-8')
    
    return bcrypt.checkpw(plain_bytes, hashed_bytes)

# =========================
# JWT Handling
# =========================
def create_access_token(
    subject: Union[str, int],
    expires_delta: Optional[timedelta] = None,
    extra_claims: Optional[dict[str, Any]] = None,
) -> str:
    """
    Create a JWT token with subject and optional expiration.
    """
    to_encode: dict[str, Any] = {"sub": str(subject)}

    if extra_claims:
        to_encode.update(extra_claims)

    expire = datetime.now(timezone.utc) + (
        expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )

def decode_access_token(token: str) -> Optional[dict[str, Any]]:
    """
    Decode a JWT token. Returns payload if valid, None if invalid.
    """
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
        return payload
    except JWTError:
        return None

def is_token_expired(token: str) -> bool:
    """
    Check if a JWT token is expired or invalid.
    """
    payload = decode_access_token(token)
    if not payload:
        return True  # Invalid token is treated as expired

    exp = payload.get("exp")
    if not exp:
        return True  # No expiration claim means expired

    # Ensure exp is datetime
    if isinstance(exp, int):
        exp_dt = datetime.fromtimestamp(exp, tz=timezone.utc)
    elif isinstance(exp, datetime):
        exp_dt = exp
    else:
        return True

    return datetime.now(timezone.utc) > exp_dt
