from fastapi import Depends, FastAPI, HTTPException
from model import Product
from database import session
import database_model
from database import engine
from sqlalchemy.orm import Session

app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)

products = [
    Product(id=0, name="Phone", description="Smart Phone", price=1000, quantity=2),
    Product(id=1, name="TV", description="Smart TV", price=5000, quantity=2),
]


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def _init_db():
    db = session()
    count = db.query(database_model.Product).count
    if count == 0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()


_init_db()


@app.get("/")
def great():
    return "Hello"


@app.get("/products")
def get_all(db: Session = Depends(get_db)):
    db_products = db.query(database_model.Product).all()
    return db_products


@app.get("/products/{id}")
def get_by_id(id: int, db: Session = Depends(get_db)):
    db_product = (
        db.query(database_model.Product).filter(database_model.Product.id == id).first()
    )
    if db_product:
        return db_product
    raise HTTPException(status_code=404, detail="Product id not found")


@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product


@app.put("/products")
def update_products(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = (
        db.query(database_model.Product).filter(database_model.Product.id == id).first()
    )
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Data Updated"
    else:
        return "No Data Found"


@app.delete("/products/{id}")
def delete_data(id: int, db: Session = Depends(get_db)):
    db_product = (
        db.query(database_model.Product).filter(database_model.Product.id == id).first()
    )
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Successful Deleted"
