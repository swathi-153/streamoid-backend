from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Product

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/products")
def list_products(page: int = 1, limit: int = 10, db: Session = Depends(get_db)):
    offset = (page - 1) * limit
    products = db.query(Product).offset(offset).limit(limit).all()
    return products

@router.get("/products/search")
def search_products(
    brand: str | None = None,
    color: str | None = None,
    minPrice: float | None = None,
    maxPrice: float | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    if brand:
        query = query.filter(Product.brand == brand)
    if color:
        query = query.filter(Product.color == color)
    if minPrice is not None:
        query = query.filter(Product.price >= minPrice)
    if maxPrice is not None:
        query = query.filter(Product.price <= maxPrice)

    return query.all()
