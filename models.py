from sqlalchemy import Column, Integer, String, Text, Numeric
from database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    author = Column(String(200), nullable=False)
    desc = Column(Text)
    price = Column(Numeric(18, 2))
    color = Column(String(50))
