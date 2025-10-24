from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

# -------------------------------
# Config
# -------------------------------
SECRET_KEY = "your-secret-key"  # Replace with a strong secret in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


# -------------------------------
# Password functions
# -------------------------------
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify that the plain password matches the hashed password.
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Hash a password safely using PBKDF2-SHA256.
    """
    return pwd_context.hash(password)


# -------------------------------
# JWT token functions
# -------------------------------
def create_access_token(data: dict, expires_delta: timedelta = None) -> str:
    """
    Create a JWT token with optional expiration.
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
