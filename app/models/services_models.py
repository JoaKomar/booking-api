from app.database.database import Base
from sqlalchemy import Column,Integer,String,DateTime,Time,Numeric, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

class Services(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    description = Column(String(255), nullable=False)
    duration_minutes = Column(Integer,nullable=False)
    price = Column(Numeric, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime,default= lambda: datetime.now(timezone.utc).replace(microsecond=0))

    business = relationship("Businesses", back_populates="services")
    bookings = relationship("Bookings", back_populates="services")

    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
