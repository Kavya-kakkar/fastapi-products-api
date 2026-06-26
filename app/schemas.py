from pydantic import BaseModel
from datetime import datetime

class ProductOut(BaseModel):
    id: int
    name: str
    category: str
    price: float
    created_at: datetime

class ProductCreate(BaseModel):
    name: str
    category: str
    price: float

    class Config:
        from_attributes = True