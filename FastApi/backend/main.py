from fastapi import FastAPI, Depends,HTTPException,Path
from fastapi.middleware.cors import CORSMiddleware
import uvicorn 
from models import Product
app=FastAPI()
import db_model
from database import session
from database import engine
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
db_model.Base.metadata.create_all(bind=engine)


def db_session():
    db=session()
    try:
        yield db
    finally:
        db.close()


# @app.get('/')
# async def get_root():
#     return {"messsage":"hello world"}

@app.get('/products')
async def get_products(db: session = Depends(db_session)):
    return db.query(db_model.Product).all()

@app.get('/products/{id}')
async def get_product(id:int,db: session = Depends(db_session)):
    product=db.query(db_model.Product).filter(db_model.Product.id==id).first()
    if product:
        return product
    raise HTTPException(status_code=404,detail="product not found")

    
@app.post('/products')
async def create_products(product:Product,db: session = Depends(db_session)):
    db.add(db_model.Product(**product.model_dump()))
    db.commit()
    return {"message":"added product succesfully"}


@app.put('/products/{id}')
async def update_product(id:int,product:Product,db: session = Depends(db_session)):
    db_product=db.query(db_model.Product).filter(db_model.Product.id==id).first()
    if db_product:
        for key, value in product.model_dump().items():
            setattr(db_product, key, value)
        db.commit()
        return {"message":"updated succesfully"}
    else:
        return {"message":"product not found"}
            


@app.delete('/products/{id}')
async def delete_product(id:int,db: session = Depends(db_session)):
    db_product=db.query(db_model.Product).filter(db_model.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return {"message":"deleted succesfully"}
    else:
        return {"message":"product not found"}
        

if __name__=='__main__':
    uvicorn.run("main:app",host='127.0.0.1',port=8000,reload=True)