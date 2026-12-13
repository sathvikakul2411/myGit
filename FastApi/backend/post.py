
from fastapi import FastAPI
import uvicorn

from pydantic import BaseModel
app=FastAPI()




class User(BaseModel):
    username: str
    email: str

user_info=[
    User(username="sajani",email="sajani@gmail.com"),
    User(username="sathvik",email="akulasathvik@gmail.com")
]

@app.post("/register")
def register_user(user: User):
    user_info.append(user)
    return {
        "message": "Registration successful",
        "username": user.username,
        "email": user.email
    }

@app.get("/users")
def get_users():
    return user_info




class Item(BaseModel):
    name: str
    price: float
    quantity: int
    available: bool

@app.post("/items")
def create_product(product: Item):

    total_price = product.price * product.quantity

    return {
        "product_name": product.name,
        "price": product.price,
        "quantity": product.quantity,
        "available": product.available,
        "total_price": total_price
    }

messages_list = []
@app.get("/orders")
def get_orders():
    return messages_list


class Customer(BaseModel):
    name: str
    email: str

class Order(BaseModel):
    product: str
    quantity: int

@app.post("/orders")
def create_order(
    customer: Customer,
    order: Order
):

    messages_list.append({
        "customer": customer,
        "order": order
    })

    return {
        "customer_details": customer,
        "order_details": order,
        "message": "Order placed successfully"
    }


class courseReq(BaseModel):
    student_name: str
    student_id: int
    course_name: str
    duration:int
    is_paid:bool

class courseRes(BaseModel):
    messages:str
    student_name:str
    course_name:str


@app.post('/courses',response_model=courseRes)
async def course_reg(course:courseReq):
    return{
        "messages": "Course registration successful",
        "student_name": course.student_name,
        "student_id": course.student_id,
        "course_name": course.course_name,
        "duration": course.duration,
        "is_paid": course.is_paid
    }












if __name__ =="__main__":
    uvicorn.run("post:app",host="127.0l.0.1",port=8000,reload=True)