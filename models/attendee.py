from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from database.database import Base
from sqlalchemy.orm import relationship
#Attendee is the database model. 
#It describes how the information is stored in the database.

class Attendee(Base):
    __tablename__ = "attendees"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)

    # Connect attendee to an existing event
    event_id = Column(Integer, ForeignKey("events.id"), nullable=False)

    # Connect attendee registration to its owner.
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    #relationship to link with event and attendee
    event = relationship(
    "Event",
    back_populates="attendees") 
    
    # Relationship with User.
    user = relationship("User")