#Password hashing
from pwdlib import PasswordHash

# Create a password hashing tool using the recommended algorithm.
password_hash = PasswordHash.recommended()

# Convert the original password into a secure hash.
# Hashes a new user's password during registration.
def hash_password(password: str):
    return password_hash.hash(password)

# Check whether the submitted password matches the stored hash.
# Checks a user's password during login.
# hashed_password: str comes from your User database model
def verify_password(plain_password: str, hashed_password: str):
    return password_hash.verify(plain_password, hashed_password)
  