from pydantic import BaseModel, Field
from enum import Enum
from datetime import time

class BookingStatus(str,Enum):

    pending = "pending"
    completed = "completed"
    cancelled = "cancelled"


class Bookings(BaseModel):
    start_at : time
    end_at : time
    status: BookingStatus
    services: str