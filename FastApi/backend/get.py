from fastapi import FastAPI
import uvicorn
from models import product
app=FastAPI()



#http://127.0.0.1:8000/ -----> print root '/'
#http://127.0.0.1:8000/doc -------->swagger of fastapi
#http://127.0.0.1:8000/redoc ------------> opens browser address bar
#http://127.0.0.1:8000/openapi.json ---------->open json format

#another method for running on server command in command promt --> uvicorn main:app --reload


#default root 
@app.get('/')
async def root():
    return {"message":"hello world"}
 

#paramter passing
@app.get('/student/{student_id}')
async def about(student_id:int):
    return {"message":"He is the good boy in the cse","student_id":student_id}

#query paramter
@app.get('/student')
async def about(course:str|None=None):
    return {"message":"He is the good boy in the cse","course":course}

#multiple query parmater
@app.get('/student')
async def student_info(course:str,college:str|None,dept:str|None):
    student_info={"messages":"hello worlds","course":course}
    if college is not None:
        student_info["s_college"]=college
    if dept is not None:
        student_info["s_dept"]=dept
    return student_info

#optional query paramter
@app.get('/students/ss')
async def about(course:str="cse"):
    return {"message":"He is the good boy in the cse","course":course}


products=[
    product(name="sathvik",price=23.00,quantity=124),
    product(name='sajani',price=27.0,quantity=288)
]
@app.get('/products')
async def products_all():
    return products

#parameter passing
@app.get('/product/{id}')
async def products_all(id:int):
    if id is 0:
        return products[id]
    if id is 1:
        return products[id]

    return f"not found such {id} product"

#query passing
@app.get('/product')
async def products_all(id:int):
    if id is 0:
        return products[id]
    if id is 1:
        return products[id]
    
    return f"not found such {id} product"

if __name__ =="__main__":
    uvicorn.run("get:app",host="127.0.0.1",port=8000,reload=True)