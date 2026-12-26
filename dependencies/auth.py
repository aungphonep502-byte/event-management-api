from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from database.database import get_db
from models.user import User
from services.token import verify_access_token

# security gets the token, and Depends(security) passes it into the function
security = HTTPBearer(auto_error=False)

# JWT verification 
# User registration and login
# Find out which user is making the request.
def get_current_user(
    # Get the Bearer token sent by the user.
    credentials: HTTPAuthorizationCredentials = Depends(security),
    # Get a database session to work with the database
    db: Session = Depends(get_db)
):

    # Check if the user sent a token.
    # Check whether the user sent a token
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated", # Tell the user
            headers={"WWW-Authenticate": "Bearer"} # Ask the user to send a token.
        )
    # It checks the JWT token and returns the user's information stored inside the token.
    payload = verify_access_token(credentials.credentials)

    # Check if the token is valid and not expired.
    # Check whether the token is valid
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )
    # sub means subject; it gets the user's ID stored inside the JWT token.
    user_id = payload.get("sub")

    # Check if the token has a user ID.
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token data",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        # Change the user ID into a number.
        user_id = int(user_id)
    except (ValueError, TypeError):
        # Stop if the user ID is not a valid number.
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token data",
            headers={"WWW-Authenticate": "Bearer"}
        )
    # Find this user in the database.
    current_user = db.query(User).filter(
        User.id == user_id
    ).first()

    # Check if this user exists in the database.
    if current_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"}
        )

    # Return the user's database information.
    return current_user                    