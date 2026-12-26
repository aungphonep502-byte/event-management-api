from pydantic import BaseModel, Field, EmailStr,field_validator, ConfigDict
# Validate information when creating an attendee
class AttendeeCreate(BaseModel):
    #advanced pydantic with Field(min_length, max_length)
    name: str = Field(min_length=2, max_length=50)
    #name: str #normal check
    email: EmailStr #advanced pydantic 
    event_id: int = Field(gt=0) #advanced pydantic 

    #Advanced Pydantic validation with custom validation
    #Apply custom validation to the name field.
    @field_validator("name")
    #Define this validator as a class method.
    @classmethod
    #cls: Refers to the Pydantic model class.
    #value: Contains the submitted name.
    def validate_name(cls, value):
        # Check whether the name contains any numbers.
        #any(): Returns True if at least one character matches.
        if any(char.isdigit() for char in value):
            # raise ValueError(): Reject the name if it contains a number.
            raise ValueError("Name cannot contain numbers")
        #Removes spaces from both ends.    
        return value.strip()

# Validate information when updating an attendee
class AttendeeUpdate(BaseModel):
    name: str
    email: EmailStr
    event_id: int = Field(gt=0)


# Define information returned to the user
class AttendeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    event_id: int
    # Allow Pydantic to read data directly from database objects.
    model_config = ConfigDict(from_attributes=True)
    '''
    class Config:
    # Allows Pydantic to read data directly from database model objects (SQLAlchemy).
    # It can access object attributes, such as name, email and event_id.
    # SQLAlchemy database object
    #attendee.name
    #attendee.email
    # Pydantic can read these attributes
    # and convert them into an API response.
        from_attributes = True
    '''