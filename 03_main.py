from fastapi import FastAPI

app = FastAPI()

# Path Parameters

@app.get("/student/{student_id}")
def get_student(student_id : int):
    return{
        "student_id" : student_id
    }

# Query parameters

@app.get("/students")
def get_students(course: str):
    return {
        "course": course
    }

# Multiple Query parameters
@app.get("/search")
def search_students(course: str, age: int):
    return {
        "course": course,
        "age": age
    }

# Optional Query parameters

@app.get("/products")
def get_products(category: str = "All", price : int = 0):
    return{
        "category": category,
        "price" : price
    }

@app.get("/products/{product_id}")
def get_product(product_id : int, category : str="General", price: int=100, in_stock: bool=True):
    return{
        "product_id" : product_id,
        "category" : category,
        "price": price,
        "in_stock": in_stock
    }