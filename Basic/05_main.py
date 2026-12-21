from fastapi import FastAPI, status, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()

class StudentResponse(BaseModel):
    name : str
    age: int
    email : str

@app.get("/student", response_model = StudentResponse)
def get_student():
    return{
        "name": "Asim",
        "age":22,
        "email": "asim@gmail.com",
        "password":"12344556"
    }


class ProductResponse(BaseModel):
    name:str
    price: float
    category : str
    discount:float | None = None

@app.get("/product", response_model = ProductResponse)
def get_product():
    return{
        "name":"Laptop",
        "price":"55000",
        "category": "Electronics",
        "secret_code":"XYZ123"
    }

class UserResponse(BaseModel):
    username:str
    email:str
    age:int

@app.get("/user", response_model = UserResponse)
def get_user():
    return{
        "username":"asim123",
        "email":"asim@123gmail.com",
        "age":21,
        "password": "Asim@123"
    }

@app.post("/products", status_code = status.HTTP_201_CREATED)
def create_product():
    return{
        "message": "product created successfully"
    }


@app.get("/students/{student_id}",status_code=status.HTTP_200_OK)
def get_student(student_id : int):
    if student_id == 999:
        raise HTTPException(
            status_code = 404,
            detail = "Student not found"
        )
    return{
        "student_id":student_id,
        "status":"Student found"
    }

@app.get("/products/{product_id}",status_code=status.HTTP_200_OK)
def get_product(product_id:int):
    if product_id == 100:
        raise HTTPException(
            status_code = 404,
            detail = "Product not found"
        )
    return {
        "product_id": product_id,
        "Message":"Product found"
    }


@app.get("/admin", status_code = status.HTTP_200_OK)
def get_admin(is_admin : bool = Query(default = False)):
    if not is_admin:
        raise HTTPException(
            status_code = 403,
            detail = "Access forbidden"
        )
    return{
        "Message":"Welcome Admin"
    }


class StudentResponse(BaseModel):
    student_id : int
    name : str
    course : str

@app.get("/studentsk/{student_id}", response_model = StudentResponse, status_code = status.HTTP_200_OK)
def get_student(student_id : int):
    if student_id == 100:
        raise HTTPException(
            status_code = 404,
            detail = "Student not Found"
        )
    return{
        "student_id":student_id,
        "name":"Asim",
        "course":"BTech CSE",
        "password": "harry@123"
    }
