# JWT authentication
import os
import jwt

from datetime import datetime, timedelta, timezone
from jwt.exceptions import InvalidTokenError

SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("ERROR")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm = ALGORITHM
    )    
    return encoded_jwt
































# Get the secret key from the environment.
SECRET_KEY = os.getenv("SECRET_KEY")

# Stop the app if the secret key is missing.
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY environment variable is missing")

# Choose the algorithm used to sign and verify tokens.
ALGORITHM = "HS256"

# Set how long the access token is valid.
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Create a new access token for the user.
def create_access_token(data: dict):
    # Copy the user data without changing the original.
    to_encode = data.copy()
    # Set the time when the token will expire.
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    # Add the expiration time to the token data.
    to_encode.update({"exp": expire})
    # Sign the data and create a JWT token.
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    # Return the new access token.
    return encoded_jwt

# Check if the access token is valid.
def verify_access_token(token: str):

    try:
        # Decode the token and check its signature and expiration.
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        # Return the data stored inside the token.
        return payload

    except InvalidTokenError:
        # Return None if the token is invalid or expired.
        return None    