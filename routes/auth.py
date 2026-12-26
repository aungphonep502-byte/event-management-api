from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import get_db
from models.user import User
from schemas.user_schema import UserCreate, UserLogin, UserResponse
from services.security import hash_password, verify_password
from services.token import create_access_token #JWT

from dependencies.auth import get_current_user
# User registration and login

# Create a router for login and registration.
# Separate the section in the document 
router = APIRouter(prefix="/auth", tags=["Authentication"])

# Register a new user.
# response_model: Choose what information to return.
# status_code=201: Show that a new user was created.
@router.post("/register", response_model=UserResponse, status_code=201)
def register_user(user: UserCreate, db: Session = Depends(get_db)):

    # Check if the email already exists.
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    # Stop if the email is already used.
    if existing_user is not None:
        raise HTTPException(
            status_code=409,  # 409 means the email is already used.
            detail="Email is already registered"
        )
    # Create a new user.
    new_user = User(
        name=user.name,  # Get the name from the request.
        email=user.email,  # Get the email from the request.
        hashed_password=hash_password(user.password)  # Hash the password before saving.
    )

    # Save the user safely.
    try:
        # Add the new user to the database session.
        db.add(new_user)

        # Save the changes to the database.
        db.commit()

        # Get the latest user data from the database.
        db.refresh(new_user)

    except Exception:
        # Cancel the changes if an error happens.
        db.rollback()

        # Show the error again.
        raise

    # Return the user's information.
    # Do not return the password or its hash.
    return new_user     

# Log in an existing user.
@router.post("/login")
def login_user(user_data: UserLogin, db: Session = Depends(get_db)):

    # Find the user by email.
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    # Reject the login if the email does not exist.
    if existing_user is None:
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )

    # Check whether the submitted password matches the stored hash.
    if not verify_password(
        user_data.password,
        existing_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )    
    '''
    # Login credentials are correct.
    return {
        "message": "Login successful",
        "user_id": existing_user.id,
        "email": existing_user.email
    }    
    '''
    #JWT
    # Store the user's ID inside the token.
    access_token = create_access_token(
        #sub means subject. It identifies who the token belongs to.
        data={"sub": str(existing_user.id)}
    )
    # Return the access token to the user.
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

#JWT
# Get the details of the currently logged-in user.
# Return only the fields defined in UserResponse.
@router.get("/me", response_model=UserResponse)
def get_my_account(
    # Get the current user by checking their login token.
    current_user: User = Depends(get_current_user)
):  
    # Return the current user's information.
    return current_user