# for the checking the information
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
#only check for valid data
#not receive data
class EventCreate(BaseModel):
    name: str 
    description: str
    location: str 
    event_date: datetime #Event date must be a valid date and time.
    capacity: int = Field(gt=0) #capacity must be greater than zero.
#response to the users from the server     
class EventResponse(BaseModel):
    id: int
    name: str
    description: str
    location: str
    event_date: datetime
    capacity: int    

    # Allows Pydantic to read data from SQLAlchemy database objects
    # using their attributes instead of requiring a dictionary.
    model_config = ConfigDict(from_attributes=True)
        
class EventUpdate(BaseModel):
    name: str
    description: str
    location: str
    event_date: datetime
    capacity: int = Field(gt=0)    

 