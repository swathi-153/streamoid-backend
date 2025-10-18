from pydantic import BaseModel

class ProductBase(BaseModel):
    sku: str
    name: str
    brand: str
    color: str | None = None
    size: str | None = None
    mrp: float
    price: float
    quantity: int

    class Config:
        orm_mode = True
