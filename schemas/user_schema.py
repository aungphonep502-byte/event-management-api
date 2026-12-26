from pydantic import BaseModel, EmailStr, Field, ConfigDict

# User registration and login

# Validate information when registering a user.
class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)
# Validate information when logging in.
class UserLogin(BaseModel):
    email: EmailStr
    password: str
# Define the information returned after registration.
class UserResponse(BaseModel):
    
    id: int
    name: str
    email: EmailStr
    role: str # RBAC 

    # Allow Pydantic to read data directly from SQLAlchemy models.
    model_config = ConfigDict(from_attributes=True)