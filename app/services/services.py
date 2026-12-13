from app.database.database import Session
from app.models.users_models import Users
from app.models.businesses_models import Businesses
from app.schemas.businesses_schemas import Business
from fastapi import HTTPException
from typing import Optional

def search_user(user: Users,db: Session) -> Users:
    found_user = db.query(Users).filter(Users.id == user.id).first()
    if not found_user:
        raise HTTPException(status_code=404, detail="Not Found")

    return found_user
    

def search_business(business_name: Businesses, db: Session) -> Optional[Businesses]:
    search_pattern = (f"%{business_name}%")

    found_business = db.query(Businesses).filter(Businesses.name.ilike(search_pattern)).first()
    if found_business is None:
        return False

    return found_business


