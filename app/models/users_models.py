from app.database.database import Base
from sqlalchemy import Column,Integer,String, DateTime, Boolean, func
from sqlalchemy.orm import relationship

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(30), default="client")
    created_at = Column(DateTime,nullable=False, server_default=func.now())
    deleted = Column(Boolean, default=False)

    businesses = relationship("Businesses", back_populates="user")
    bookings = relationship("Bookings", back_populates="user")