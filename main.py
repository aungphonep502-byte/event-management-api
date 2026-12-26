#runs the main backend app
from fastapi import FastAPI
from routes.event import router as event_router
from routes.attendee import router as attendee_router
from database.database import engine, Base
from models.event import Event
from models.attendee import Attendee
from models.user import User # User registration and login
from routes.auth import router as auth_router
#Create application
#hold and manage the api features that built
app = FastAPI(
    title="Event Management API",
    description="Backend API for managing events and attendees",
    version="1.0.0"
)
#to create the actual database tables from your Python model classes.
Base.metadata.create_all(bind=engine)
#This allows the backend to receive requests through those endpoints.
app.include_router(event_router) #connects the event endpoints (URL) to the main app.
app.include_router(attendee_router)
app.include_router(auth_router)
#Create first API endpoint
#An endpoint is an address that allows 
#another application to communicate with my backend.
@app.get("/")
def home():
    return {
        "message": "Welcome to Event Management API"
    }
