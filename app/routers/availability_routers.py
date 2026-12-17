from fastapi import APIRouter,Depends, HTTPException
from app.database.database import get_db, Session
from app.auth.jwt import get_current_user
from app.models.availability_models import Availability
from app.schemas.availability_schemas import AvailabilityRequest, AvailabilityResponse
from app.models.users_models import Users
from datetime import time

from app.services.services import search_business

router = APIRouter(prefix="/availability")

@router.post("/",response_model=AvailabilityResponse)
def create_business_availability(availability: AvailabilityRequest,
                                 user: Users = Depends(get_current_user),
                                 db: Session = Depends(get_db)):

    business = search_business(availability.business_name,db)

    if not business:
        raise HTTPException(status_code=404, detail="Not Found")

    if user.role != "admin":
        if business.owner_id != user.id:
            raise HTTPException(status_code=403, detail="Unauthorized")
    

    new_availability = Availability(weekday=availability.weekday,
                                    start_time=availability.start_time,
                                    end_time=availability.end_time,
                                    business_id=business.id)

    db.add(new_availability)
    db.commit()
    db.refresh(new_availability)

    return {"id" : new_availability.id,
            "start_time" : new_availability.start_time,
            "end_time" : new_availability.end_time,
            "business_name" : business.name}