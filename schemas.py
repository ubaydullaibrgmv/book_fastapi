from pydantic import BaseModel
from  decimal import Decimal
from typing import Optional

class BookCreate(BaseModel):
    title: str
    author : str
    desc: Optional[str]= None
    price: Decimal
    color: Optional[str]= None

class BookResponse(BookCreate):
    id : int

    class Config:
        orm_mode= True