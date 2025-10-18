import csv
from fastapi import APIRouter, UploadFile, Depends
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

@router.post("/upload")
async def upload_csv(file: UploadFile, db: Session = Depends(get_db)):
    content = await file.read()
    decoded = content.decode("utf-8").splitlines()
    reader = csv.DictReader(decoded)

    stored = 0
    failed = []

    for i, row in enumerate(reader, start=1):
        required = ["sku", "name", "brand", "mrp", "price"]
        if any(not row.get(field) for field in required):
            failed.append({"row": i, "error": "Missing required fields"})
            continue

        try:
            mrp = float(row["mrp"])
            price = float(row["price"])
            quantity = int(row.get("quantity", 0))
        except:
            failed.append({"row": i, "error": "Invalid number format"})
            continue

        if price > mrp or quantity < 0:
            failed.append({"row": i, "error": "Invalid price/quantity"})
            continue

        product = Product(
            sku=row["sku"],
            name=row["name"],
            brand=row["brand"],
            color=row.get("color"),
            size=row.get("size"),
            mrp=mrp,
            price=price,
            quantity=quantity
        )

        try:
            db.add(product)
            db.commit()
            stored += 1
        except:
            db.rollback()
            failed.append({"row": i, "error": "Duplicate or DB error"})

    return {"stored": stored, "failed": failed}
