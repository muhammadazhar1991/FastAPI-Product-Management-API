import fastapi                          #web framework like django and flask
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from utils import Products
import pydantic
from pydantic import BaseModel
from utils import SessionLocal
from utils import engine 
from utils import database_model
from sqlalchemy.orm import Session
from fastapi import Depends

database_model.Base.metadata.create_all(bind=engine)  #make the connection to DB
app=FastAPI()               
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],        #IN frotend, all the IDs, and input data must be same as mentioned. this is very improtnat *** otherwise wont work
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/home")
def greet():
    return "Welcome to the Products"

products=[ Products( id=2, name= "Phone", description="Mobile", price=780, quantity= 2), 
           Products( id=1, name="Picture", description="Personal",price=900, quantity= 32),
           Products( id=3, name="Cosmetics", description="Shampoo",price=1900, quantity= 35),
         ]

def init_db():
    db =SessionLocal()
    count=db.query(database_model.Products).count()  
    if count == 0:
        for product in products:
              db.add(database_model.Products(**product.model_dump()))    
                                                                       
        db.commit()     

init_db()
def get_db():
     db =SessionLocal()
     try:
        yield db     
     finally:
         db.close()            

@app.get("/products")       

def get_products (db: Session = Depends(get_db)):       
    db_products=db.query(database_model.Products).all() 
    return db_products

@app.get("/products/{id}")


def get_products_by_id(id : int, db: Session=Depends(get_db)):
    db_product = db.query(database_model.Products).filter(database_model.Products.id==id).first()
   #we shoudl use .filter() command to filter by id and .first() to get first if multiple
    if db_product:
        return db_product
    else:
        return "No Product found"
    
@app.post("/products")

def add_product(product: Products, db: Session = Depends(get_db)):
    db.add(database_model.Products(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")

def update_product(id: int, product: Products, db: Session=Depends(get_db)):
    db_product=db.query(database_model.Products).filter(database_model.Products.id==id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product updated"
    else:
        return "No product found"
    
@app.delete("/products/{id}")

def delete_product(id:int, db:Session=Depends(get_db)):
    db_product=db.query(database_model.Products).filter(database_model.Products.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted"
    else:
        return "No product found"