# RBAC 
from fastapi import Depends, HTTPException, status
from models.user import User
from dependencies.auth import get_current_user

# After auth.py (dependencies) success
# Check whether the current user is an admin.
def admin_required(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return current_user    