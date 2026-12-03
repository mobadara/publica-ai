
from app.database import Base
from sqlalchemy import Column, Integer, String



class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(80), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(25), nullable=True)
    city = Column(String(80), nullable=True)
    