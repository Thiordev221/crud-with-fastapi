from fastapi import FastAPI, Depends

from models import Product
from database import session
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

database_models.Base.metadata.create_all(bind=session.get_bind())

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)
products= [
  {
    "id": 1,
    "name": "Laptop",
    "description": "Ordinateur portable haute performance avec processeur Intel i7",
    "price": 1299.99,
    "quantity": 15
  },
  {
    "id": 2,
    "name": "Souris sans fil",
    "description": "Souris ergonomique avec batterie longue durée",
    "price": 29.99,
    "quantity": 50
  },
  {
    "id": 3,
    "name": "Clavier mécanique",
    "description": "Clavier gaming RGB avec switches Cherry MX",
    "price": 149.99,
    "quantity": 25
  },
  {
    "id": 4,
    "name": "Moniteur 4K",
    "description": "Écran 27 pouces ultra haute définition avec HDR",
    "price": 499.99,
    "quantity": 10
  },
  {
    "id": 5,
    "name": "Casque audio",
    "description": "Casque Bluetooth avec réduction de bruit active",
    "price": 199.99,
    "quantity": 32
  }
]

def db_init():
  db = session
  if db.query(database_models.Product).count() == 0:
    for product in products:
        db.add(database_models.Product(**product))
    db.commit()

db_init()

def get_db():
    db = session
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def greetings():
    return "Hello developers"


@app.get("/products/")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(database_models.Product).all()


@app.get("/products/{product_id}")
def get_product_by_id(product_id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if product:
        return product
    return {"message": "Product not found"}

@app.post("/products/")
def add_product(product: Product, db: Session = Depends(get_db)):
    product = database_models.Product(**product.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return {"message": "Product added successfully", "product": product}


@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product, db: Session = Depends(get_db)):
    product_found = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if product_found:
        product_found.name = updated_product.name
        product_found.description = updated_product.description
        product_found.price = updated_product.price
        product_found.quantity = updated_product.quantity
        db.commit()
        return {"message": "Product updated successfully", "product": product_found}
    return {"message": "Product not found"}


@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_found = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()
    if product_found:
        db.delete(product_found)
        db.commit()
        return {"message": "Product deleted successfully"}
    return {"message": "Product not found"}