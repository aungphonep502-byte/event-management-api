import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Load database settings from the .env file.
load_dotenv()

# Get the PostgreSQL database URL
DATABASE_URL = os.getenv("DATABASE_URL")

# Check if the database URL exists.
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is missing from .env")

# Connect to the PostgreSQL database.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

'''
# Connect to the SQLite database
#Specifies where the SQLite database is located.
DATABASE_URL = "sqlite:///./event_management.db"
#engine-> Creates the connection configuration for the database.
#create_engine-> Manages communication with the database.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
'''

# Create database sessions
#sessionmaker-> Creates a tool to open sessions.
#SessionLocal()-> Opens a database session.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Open a database session for each request.
Base = declarative_base()
def get_db():
    # Open a database session.
    db = SessionLocal()
    try:
        # Give the database session to the API.
        yield db
    finally:
        #Close the session when the request is finished.
        db.close()