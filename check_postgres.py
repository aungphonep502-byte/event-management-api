import os
import psycopg
from dotenv import load_dotenv

# Load database settings from the .env file.
load_dotenv()

# Get the PostgreSQL connection URL.
DATABASE_URL = os.getenv("DATABASE_URL")

try:
    # Connect to the PostgreSQL database.
    connection = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="event_management",
    user="postgres",
    password="MyNewPassword123!"
    )

    # Show a success message.
    print("PostgreSQL connection successful!")

    # Close the database connection.
    connection.close()

except Exception as error:
    # Show an error message if the connection fails.
    print("PostgreSQL connection failed!")

    # Show the error details.
    print(error)