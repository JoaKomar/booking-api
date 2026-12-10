from app.database.database import Base
from sqlalchemy import Column,SmallInteger,Integer,Time, ForeignKey
from sqlalchemy.orm import relationship

class Availability(Base):
    __tablename__ = "availability"

    id = Column(Integer, primary_key=True)
    weekday = Column(SmallInteger, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)

    business = relationship("Businesses", back_populates="availability")

    business_id = Column(Integer, ForeignKey("businesses.id"), nullable=False)
