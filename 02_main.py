from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class StudentData(BaseModel):
    name : str = Field(min_length = 3)
    age : int = Field(ge = 18)
    course : str
    marks : Optional[float] = Field(default = None, ge=0, le = 100)
    status : str = "Active"

@app.post("/student-details")
def student_details(data : StudentData):
    return{
        "name": data.name,
        "age" : data.age,
        "course" : data.course,
        "marks" : data.marks,
        "status": data.status
    }

