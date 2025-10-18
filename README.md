

##  Features
- Upload products via CSV
- Validate rows before saving
- Store valid data in SQLite
- List products with pagination
- Search by brand, color, or price range

---

##  Setup

###  Create & Activate Virtual Env
python -m venv venv
venv\Scripts\activate

###  Install Requirements
pip install fastapi uvicorn sqlalchemy python-multipart pydantic

---

##  Run Server
uvicorn main:app --reload
(or)
python -m uvicorn main:app --reload

Open Swagger Docs:
http://localhost:8000/docs

---

##  API Endpoints

###  POST /upload
- Body → form-data → key: `file` → select CSV
- Validates:
  - price ≤ mrp
  - quantity ≥ 0
  - sku, name, brand, mrp, price are required
- Example:
curl -X POST -F "file=@products.csv" http://localhost:8000/upload

---

###  GET /products
- Query params: page, limit
Example:
http://localhost:8000/products?page=1&limit=10

---

###  GET /products/search
Filters:
- brand
- color
- minPrice
- maxPrice

Examples:
- /products/search?brand=Ethniq
- /products/search?color=Red
- /products/search?minPrice=500&maxPrice=2000

---

##  Example CSV (products.csv)

sku,name,brand,color,size,mrp,price,quantity
TSHIRT-RED-001,Classic Cotton T-Shirt,StreamThreads,Red,M,799,499,20
POLO-GRN-003,Heritage Polo,StreamThreads,Green,XL,1299,999,8

(Add full data as required)

---

##  Project Structure

backend/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── routers/
│   ├── upload.py
│   ├── products.py
├── products.csv
├── README.md
└── venv/

---

##  Push to GitHub

git init  
git add .  
git commit -m "Initial commit"  
git branch -M main  
git remote add origin <repo_url>  
git push -u origin main
