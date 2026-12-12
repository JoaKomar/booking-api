from fastapi import APIRouter,Depends
from app.database.database import get_db
from app.auth.jwt import get_current_user


router = APIRouter(prefix="/booking")


@router.post("/")
async def create_booking():
    pass