from typing import Optional
from pydantic import BaseModel

class CustomerBase(BaseModel):
    name: str
    email: str
    

class Customer(CustomerBase):
    id: int
    phone: Optional[str] = None
    city: Optional[str] = None

class CustomerOut(CustomerBase):
    phone: Optional[str] = None
    city: Optional[str] = None