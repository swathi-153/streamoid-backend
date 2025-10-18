from sqlalchemy import Column, String, Integer, Float
from database import Base

class Product(Base):
    __tablename__ = "products"

    sku = Column(String, primary_key=True, index=True)
    name = Column(String)
    brand = Column(String)
    color = Column(String, nullable=True)
    size = Column(String, nullable=True)
    mrp = Column(Float)
    price = Column(Float)
    quantity = Column(Integer)
