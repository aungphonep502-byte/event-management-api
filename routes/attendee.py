from fastapi import APIRouter, Depends, HTTPException
#Session = Represents a connection session that allows
# Python to work with the database.
from sqlalchemy.orm import Session
from database.database import get_db
from schemas.attendee import AttendeeCreate, AttendeeUpdate, AttendeeResponse
#Attendee is the database model. 
#It describes how the information is stored in the database.
from models.attendee import Attendee
from models.event import Event
from models.user import User
from routes.auth import get_current_user
#Creates a router for grouping related API endpoints.
#Contains event-related API endpoints
router = APIRouter() 

@router.get("/attendees/{attendee_id}", response_model=AttendeeResponse)
# Receives the ID from the URL.
def get_attendee(attendee_id: int, db: Session = Depends(get_db)):

    # Receive the requested ID
    print("Requested ID:", attendee_id)

    # Find the event in the database
    attendee = db.query(Attendee).filter(Attendee.id == attendee_id).first()

    print("Database result:", attendee)

    # Check whether the event exists
    if attendee is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Attendee not found"
        )

    # Return the attendee information
    return attendee

#Relationship 
@router.get("/attendees/{attendee_id}/events")
# Receives the ID from the URL.
def get_events_using_relationship_attandee(attendee_id: int, db: Session = Depends(get_db)):

    # Find the event in the database
    attendee = db.query(Attendee).filter(Attendee.id == attendee_id).first()
    # Check whether the event exists
    if attendee is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Attendee not found"
        )

    # Return the attendee information
    return attendee.event

@router.get("/attendees", response_model=list[AttendeeResponse])
def get_all_attendee(db: Session = Depends(get_db)):
    # Get all events stored in the database.
    attendees = db.query(Attendee).all()
    #for attendee in attendees:
        #print("ID:", attendee.id)
        #print("Name:", attendee.name)
        #print("Email:", repr(attendee.email))
        #print("Event ID:", attendee.event_id)
        #print("-------------------")
    # Return the events to the user.
    return attendees 
#user sends a POST request to /events when they want to create a new event.
#get the info from users afer valid and hold in the routes, 
#and then use database to store those hold data
@router.post("/attendees", response_model = AttendeeResponse)
def create_attendee(attendee: AttendeeCreate, 
                    db: Session = Depends(get_db),
                    current_user: User = Depends(get_current_user)):

    #1 Check whether the requested event exists
    event = db.query(Event).filter(Event.id == attendee.event_id).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )
    #2 Prevent duplicate registration.
    existing_attendee = db.query(Attendee).filter(
        Attendee.email == attendee.email,
        Attendee.event_id == attendee.event_id
    ).first()

    if existing_attendee is not None:
        raise HTTPException(
            status_code=409,
            detail="You have already registered for this event"
        )    
    # 3. Count existing attendees for this event.
    attendee_count = db.query(Attendee).filter( #Filter = Find the matching people.
        Attendee.event_id == attendee.event_id
    ).count() #Count = Count the matching people.

    if attendee_count >= event.capacity:
        raise HTTPException(
            status_code=400,
            detail="Event is full"
        )    
    # Convert user information into a database model object.
    new_attendee = Attendee(
        name=attendee.name,
        email=attendee.email,
        event_id=attendee.event_id,
        user_id=current_user.id
    )
    #Database transactions
    try:
        # Add the new event to the database session.
        db.add(new_attendee)
        # Save the changes permanently.
        db.commit()
        # Get the latest saved information from the database.
        db.refresh(new_attendee)    
    except Exception:
        db.rollback()
        raise    
    return new_attendee

    #only receive not response

    #return {"message": "Event created successfully",
            #"event_id": new_event.id
    #}
@router.put("/attendees/{attendee_id}", response_model = AttendeeResponse)
# Receives the ID from the URL.
def update_attendee(attendee_id: int, attendee: AttendeeUpdate, db: Session = Depends(get_db)):
    # Find the event in the database
    existing_attendee = db.query(Attendee).filter(Attendee.id == attendee_id).first()
    if existing_attendee is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Attendee not found"
        )
    # Check whether the new event exists
    event = db.query(Event).filter(Event.id == attendee.event_id).first()

    if event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )    
    # Update the event information    
    existing_attendee.name = attendee.name    
    existing_attendee.email = attendee.email
    existing_attendee.event_id = attendee.event_id
    

    db.commit()
    db.refresh(existing_attendee)

    return existing_attendee

@router.delete("/attendees/{attendee_id}")
def delete_attendee(attendee_id: int, db: Session = Depends(get_db)):
    attendee = db.query(Attendee).filter(Attendee.id == attendee_id).first()
    if attendee is None:
        # It allows me to return an HTTP error when something goes wrong.
        raise HTTPException(
            status_code=404,
            detail="Attendee not found"
        )
    db.delete(attendee)
    db.commit() 
    return {"message": "Attendee deleted successfully"}

