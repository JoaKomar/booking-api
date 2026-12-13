from fastapi import APIRouter,Depends, HTTPException
from app.database.database import get_db
from app.auth.jwt import get_current_user
from app.schemas.businesses_schemas import Business, BusinessResponse
from app.models.users_models import Users
from app.models.businesses_models import Businesses

from app.database.database import Session, get_db

from app.services.services import search_business, search_user

router = APIRouter(prefix="/businesses")

@router.post("/",response_model=BusinessResponse)
def add_business(business: Business,
                 db: Session = Depends(get_db),
                 user: Users = Depends(get_current_user)):

    if search_business(business.name, db):
        raise HTTPException(status_code=409, detail="Name already used")

    new_business = Businesses(name=business.name,
                            address=business.address,
                            phone=business.phone,
                            owner_id=user.id)

    db.add(new_business)
    db.commit()
    db.refresh(new_business)

    return new_business

