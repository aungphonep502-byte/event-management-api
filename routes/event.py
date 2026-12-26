#receive the request
#after checking the information

#Depends = Tells FastAPI to provide something a function needs, 
#such as a database session.
from fastapi import APIRouter, Depends, HTTPException
#Session = Represents a connection session that allows
# Python to work with the database.
from sqlalchemy.orm import Session
from database.database import get_db
from schemas.event import EventCreate, EventUpdate, EventResponse
#Event is the database model. 
#It describes how the information is stored in the database.
from models.event import Event
from models.user import User
from dependencies.permissions import admin_required
#Creates a router for grouping related API endpoints.
#Contains event-related API endpoints
router = APIRouter() 
 

@router.get("/get_event/{event_id}", response_model = EventResponse)
def get_event(event_id: int, db: Session = Depends(get_db)):
    print("Requested ID:", event_id)

    event = db.query(Event).filter(Event.id == event_id).first()
    print("Database Result", event)

    if event is None:
        raise HTTPException(
            status_code = 404,
            detail = "No Event Found"
        )
    return event    

@router.get("/events/{event_id}", response_model=EventResponse)
# Receives the ID from the URL.
def get_event(event_id: int, db: Session = Depends(get_db)):

    # Receive the requested ID
    print("Requested ID:", event_id)

    # Find the event in the database
    event = db.query(Event).filter(Event.id == event_id).first()

    print("Database result:", event)

    # Check whether the event exists
    if event is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    # Return the event information
    return event

#Relationship
#get attendee that match with the event     
@router.get("/events/{event_id}/attendees" )
# Receives the ID from the URL.
def get_attendee_by_using_relationship_event(event_id: int, db: Session = Depends(get_db)):

    # Find the event in the database
    event = db.query(Event).filter(Event.id == event_id).first()

    # Check whether the event exists
    if event is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    # Return the event information
    return event.attendees

#Relationship
#get attendee count by finding the matchable event_id     
@router.get("/events/{event_id}/attendee-count" )
# Receives the ID from the URL.
def get_attendee_count_by_using_relationship_event(event_id: int, db: Session = Depends(get_db)):

    # Find the event in the database
    event = db.query(Event).filter(Event.id == event_id).first()

    # Check whether the event exists
    if event is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )
    count = len(event.attendees)
    # Return the event information
    return {
        "event_name:": event.name,
        "attendee-count": count
    }

@router.get("/events", response_model=list[EventResponse])
# Create a function to get all events from the database.
# Depends(get_db) provides a database session.
def get_all_events(db: Session = Depends(get_db)):
    # Query the Event table to retrieve all events.
    # .all() returns all matching records from the database.
    events = db.query(Event).all()
    # Return the events to the user.
    return events 

#user sends a POST request to /events when they want to create a new event.
#get the info from users afer valid and hold in the routes, 
#and then use database to store those hold data
"""
@router.post("/events", response_model=EventResponse)
def create_event(event: EventCreate, db: Session = Depends(get_db)):
    # Convert user information into a database model object.
    new_event = Event(
        name=event.name,
        description=event.description,
        location=event.location,
        event_date=event.event_date,
        capacity=event.capacity
    )
    # Add the new event to the database session.
    db.add(new_event)
    # Save the changes permanently.
    db.commit()
    # Get the latest saved information from the database.
    db.refresh(new_event)
    return new_event

    #only receive not response

    #return {"message": "Event created successfully",
            #"event_id": new_event.id
    #}
    """
# create event by using the database transcations     
@router.post("/events", response_model=EventResponse)
def create_event(event: EventCreate, db: Session = Depends(get_db), 
    current_user: User = Depends(admin_required)): # checks the role
    # Convert user information into a database model object.
    new_event = Event(
        name=event.name,
        description=event.description,
        location=event.location,
        event_date=event.event_date,
        capacity=event.capacity
    )
    try:
    # Add the new event to the database session.
        db.add(new_event)
    # Save the changes permanently.
        db.commit()
    # Get the latest saved information from the database.
        db.refresh(new_event)
    #	Catch an error    
    except Exception:
        # Undo uncommitted database changes if an error occurs.
        #db.rollback() clears the failed transaction state 
        #and restores the SQLAlchemy session so it can be used for another transaction.
        db.rollback()
        # Reports the error.
        raise

    return new_event

@router.put("/events/{event_id}", response_model = EventResponse)
# Receives the ID from the URL.
def update_event(event_id: int, event: EventUpdate, db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)): # checks the role
    # Find the event in the database
    existing_event = db.query(Event).filter(Event.id == event_id).first()
    if existing_event is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )
    # Update the event information    
    existing_event.name = event.name    
    existing_event.description = event.description
    existing_event.location = event.location
    existing_event.event_date = event.event_date
    existing_event.capacity  = event.capacity

    db.commit()
    db.refresh(existing_event)

    return existing_event


@router.delete("/events/{event_id}", response_model = dict)
def delete_event(event_id: int, db: Session = Depends(get_db),
    current_user: User = Depends(admin_required)): # checks the role
    event = db.query(Event).filter(Event.id == event_id).first()
    if event is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )
    db.delete(event)
    db.commit() 
    return {"message": "Event deleted successfully"}
