from fastapi import FastAPI
from database import Base, engine
from routers import upload, products

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(upload.router)
app.include_router(products.router)
