# This file sets up a separate test database.
# It allows us to test the API without changing our normal database.
# It also creates a test client to send API requests automatically.
# Test tables are cleared before and after each test.
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database.database import Base, get_db

from models.user import User
from services.security import hash_password
from services.token import create_access_token

# Create a separate temporary database for testing.
# sqlite:// : Creates a temporary database in memory.
SQLALCHEMY_DATABASE_URL = "sqlite://"

# StaticPool : Keeps using the same test database during testing.
test_engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

# Create database sessions for testing.
TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)

# Create the test database tables.
Base.metadata.create_all(bind=test_engine)


# Open a connection to the test database.
def override_get_db():
    db = TestingSessionLocal()
    try:
        # Give the test database to the API.
        yield db
    finally:
        # Close the database connection after testing.
        db.close()


# Use the test database instead of the normal database.
app.dependency_overrides[get_db] = override_get_db


# Create a test client to send API requests.
@pytest.fixture
def client():
    # Delete old test tables.
    Base.metadata.drop_all(bind=test_engine)
    # Create new empty test tables.
    Base.metadata.create_all(bind=test_engine)

    with TestClient(app) as test_client:
        yield test_client

    # Delete test tables after each test.
    Base.metadata.drop_all(bind=test_engine)

# Create an admin test account and get an access token.
@pytest.fixture
def admin_token(client):

    # Open a connection to the test database.
    db = TestingSessionLocal()

    # Create a test admin account.
    admin_user = User(
        name="Test Admin",
        email="admin@test.com",
        hashed_password=hash_password("admin123"),
        role="admin"
    )

    # Add the admin account to the database.
    db.add(admin_user)
    db.commit()

    # Get the saved admin account information.
    db.refresh(admin_user)

    # Create an access token for the admin.
    token = create_access_token(
        data={"sub": str(admin_user.id)}
    )

    # Close the database connection.
    db.close()

    # Send the token back to the test.
    return token