from sqlalchemy import Column, Integer, String
from database.database import Base

# User registration and login
# User describes how user information is stored in the database.
class User(Base):
    # Set the database table name.
    __tablename__ = "users"
    # Unique ID for each user.
    id = Column(Integer, primary_key=True, index=True)
    # Store the user's name.
    name = Column(String, nullable=False)
    # Store the user's email. Each email must be unique.
    email = Column(String, unique=True, nullable=False, index=True)
    # Store the hashed password, not the original password.
    hashed_password = Column(String, nullable=False)
    # RBAC
    # Store the user's role (admin or user).
    role = Column(String(20), default="user", nullable=False)

    