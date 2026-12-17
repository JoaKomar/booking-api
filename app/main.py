from app.routers.auth_routers import router as auth_routers
from app.routers.businesses_routers import router as business_routers
from app.routers.availability_routers import router as availability_routers

from app.database.database import get_db, Session, Base,engine
from app.models.users_models import Users
from app.models.availability_models import Availability
from app.models.businesses_models import Businesses
from app.models.bookings_models import Bookings
from app.models.services_models import Services
from fastapi import FastAPI




app = FastAPI()

app.include_router(auth_routers)
app.include_router(business_routers)
app.include_router(availability_routers)

Base.metadata.create_all(engine)


@app.get("/health")
def health():
    return {"status" : "ok"}

