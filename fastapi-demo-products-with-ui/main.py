from fastapi import FastAPI, Depends
from models import Products
from database import dbsession, engine
import database_model
from sqlalchemy.orm import Session

app = FastAPI()

database_model.Base.metadata.create_all(bind=engine)

prodcut_list = [
    Products(id=1, name="p1",description="prodct 1", price=10, quantity=10),
    Products(id=2, name="p2",description="prodct 2", price=20, quantity=20)
]
def init_db():
    db = dbsession()
    count = db.query(database_model.Products).count()
    if count == 0:  
        for product in prodcut_list:
            db.add(database_model.Products(**product.model_dump()))
    db.commit() 
    
def get_db():
    db = dbsession()
    try:
        yield db
    finally:
        db.close()

init_db()

@app.get("/") 
def welcome():
    return "Welcome to My class"

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    all_products = db.query(database_model.Products).all()
    return all_products

@app.get("/products/{id}")
def get_product_by_id (id: int):
    for product in prodcut_list:
        if id == product.id:
            return product
    return "No products Available"

@app.post("/products")
def add_product(product: Products):
    if product:
        prodcut_list.append(product)
        return product
    else:
        return "No product to add."
