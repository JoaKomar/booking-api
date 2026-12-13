from app.database.database import Base
from sqlalchemy import Column,func,Integer,String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship

class Businesses(Base):
    __tablename__ = "businesses"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    address = Column(String(255), nullable=False)
    phone = Column(String(30), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, nullable= False, server_default=func.now())

    user = relationship("Users", back_populates="businesses")
    availability = relationship("Availability", back_populates="business")
    services = relationship("Services", back_populates="business")

    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    