from sqlalchemy import Column, Integer, String, Float
from app.db.base import Base

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String)
    amount = Column(Float)



