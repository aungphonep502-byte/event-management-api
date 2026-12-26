from sqlalchemy import Column, Integer, String, DateTime
from database.database import Base
from sqlalchemy.orm import relationship
#Event is the database model. 
#It describes how the information is stored in the database.
class Event(Base):
    __tablename__ = "events"
    # index = True -> Helps the database search using that ID faster.
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False) # Requires an event name
    description = Column(String, nullable=False)
    location = Column(String, nullable=False)
    event_date = Column(DateTime, nullable=False)
    capacity = Column(Integer, nullable=False)
    #relationship attendee to link with event and 
    attendees = relationship(
    "Attendee",
    back_populates="event"
)