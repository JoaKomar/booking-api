from app.routers.auth_routers import app as auth_routers
from app.database.database import get_db, Session, Base,engine
from app.models.users_models import Users
from app.models.availability_models import Availability
from app.models.businesses_models import Businesses
from app.models.bookings_models import Bookings
from app.models.services_models import Services
from fastapi import FastAPI


app = FastAPI()

app.include_router(auth_routers)

Base.metadata.create_all(engine)


@app.get("/health")
def health():
    return {"status" : "ok"}

