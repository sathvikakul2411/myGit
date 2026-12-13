from fastapi import FastAPI
import uvicorn 
from models import Product
app=FastAPI()
import db_model
from database import session
from database import engine

db_model.Base.metadata.create_all(bind=db_model.engine)
products=[
    Product(id=1,name="sathvik",price=24.00,quantity=233)
]

def init_db():
    db=session()
    for product in products:
        db.add(db_model.Product(**product.model_dump()))
    db.commit()

init_db()
@app.get('/')
async def get_root():
    return {"messsage":"hello world"}

@app.get('/products')
async def get_products():
    return products

@app.post('/products')
async def create_products(product:Product):
    products.append(product)
    return {"message":"added product succesfully"}

@app.put('/products')
async def update_product(id:int,product:Product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=product
            return {"message":"updated succesfully"}
        else:
            return {"messages":"product not found"}


@app.delete('/products')
async def delete_product(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[i]
            return {"message":"deleted succesfully"}
        else:
            return {"messages":"product not found"}

if __name__=='__main__':
    uvicorn.run("main:app",host='127.0.0.1',port=8000,reload=True)