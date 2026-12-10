from app.database.database import Base
from sqlalchemy import Column,Integer,String,ForeignKey,DateTime
from datetime import datetime, timezone
from sqlalchemy.orm import relationship

class Bookings(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=lambda : datetime.now(timezone.utc).replace(microsecond=0))
    updated_at = Column(DateTime, nullable=True)
    start_at = Column(DateTime,nullable=False)
    end_at = Column(DateTime, nullable=False)
    status = Column(String(60), default="pending")

    user = relationship("Users", back_populates="bookings")
    services = relationship("Services", back_populates="bookings")

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    service_id = Column(Integer, ForeignKey("services.id"), nullable=False)