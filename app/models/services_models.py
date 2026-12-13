from app.database.database import Base
from sqlalchemy import Column,Integer,func,String,DateTime,Time,Numeric, Boolean, ForeignKey
from sqlalchemy.orm import relationship


class Services(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    description = Column(String(255), nullable=False)
    duration_minutes = Column(Integer,nullable=False)
    price = Column(Numeric, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime,nullable=False,server_default=func.now())

    business = relationship("Businesses", back_populates="services")
    bookings = relationship("Bookings", back_populates="services")

    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
