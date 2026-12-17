from pydantic import BaseModel, Field
from datetime import time
from enum import Enum



class AvailabilityRequest(BaseModel):
    weekday : int = Field(ge=0, le=7)
    start_time : time
    end_time: time
    business_name : str = Field(min_length=3, max_length=150)

class AvailabilityResponse(BaseModel):
    id : int
    start_time : time
    end_time : time
    business_name : str