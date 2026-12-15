from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

# Create an FastAPI application object
app  = FastAPI()


# 1) GET and POST Method

# Get API
@app.get("/")
def home():
    return {"message": "Welcome to AI Engineer"}

@app.get("/about")
def about():
    return {"name": "Asim",
        "role": "AI Engineer"
        }

@app.get("/skills")
def skills():
    return {"skill": ["Python","Machine Learning","FastAPI"]}

@app.get("/student")
def student():
    return {"name":"Asim", "course":"BTech CSE", "year":3}


# Post API
@app.post("/greet")   
def greet(data: dict):
    name = data["name"]

    return {
        "message": f"Hello {name}"
        }

@app.post("/addnum")
def addNum(data : dict):
    num1 = data["num1"]
    num2 = data["num2"]

    return {"result": num1+num2}


# 2) Pydantic & Data Validation


# Create a pydantic model
class NumberInput(BaseModel):
    num1: int
    num2: int
@app.post("/add")
def add(data: NumberInput):
    return{
        "result": data.num1 + data.num2
    }

class StudentData(BaseModel):
    name : str = Field(min_length=3)
    age : int = Field(ge = 18)
    course : str
    marks : Optional[float] = Field(default = None, ge=0, le=100)
    status: str = "Active"

@app.post("/Student-details")
def student_details(data : StudentData):
    return{
        "name": data.name,
        "age" : data.age,
        "course" : data.course,
        "marks" : data.marks,
        "status" : data.status
    }

