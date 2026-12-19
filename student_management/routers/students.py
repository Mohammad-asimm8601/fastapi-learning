from fastapi import APIRouter, status, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database.database import get_db
import models

router = APIRouter(
    prefix= "/students",
    tags= ["Students"]
)

class Student(BaseModel):
    name: str
    course: str
    age:int

students = {}

def verify_student(student_id: int, db: Session = Depends(get_db)):

    student = db.get(models.Student, student_id)
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]

def check_account_status():
    return "Active"

@router.get("/{student_id}/dashboard")
def student_dashboard(
    student : dict = Depends(verify_student), 
    status: str = Depends(check_account_status)
    ):
    return{
        "student":student,
        "status": status
    }



@router.get("/{student_id}/profile")
def student_profile(data: dict = Depends(verify_student)):
    return data

# Create
@router.post(
    "/{student_id}",
    status_code=status.HTTP_201_CREATED
)
def create_student(student_id: int, 
                   data: Student, db: Session = Depends(get_db)):

    existing_student = db.get(models.Student, student_id)
    if existing_student is not  None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student ID already exists"
        )

    new_student = models.Student(
        student_id = student_id,
        name = data.name,
        course = data.course,
        age = data.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student

# Retrieve 
class StudentResponse(BaseModel):
    student_id: int
    name: str
    course: str
    age: int

@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK,
    
)
def get_student(student_id: int, db: Session = Depends(get_db)):

    student = db.get(models.Student, student_id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return student

# replace 

@router.put(
    "/{student_id}",
    response_model=  StudentResponse,
    status_code=status.HTTP_200_OK
)
def update_student(student_id: int, 
                   data: Student,
                   db:Session = Depends(get_db)
                   ):
    student = db.get(models.Student, student_id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student does not exist"
        )

    student.name = data.name,
    student.age = data.age,
    student.course = data.course

    db.commit()
    db.refresh(student)

    return student

# Update
class StudentUpdate(BaseModel):
    name: str | None = None
    course: str | None = None
    age: int | None = None

@router.patch(
    "/{student_id}",
    status_code=status.HTTP_200_OK,
    response_model= StudentResponse
)

def patch_student(student_id: int, 
                  data: StudentUpdate,
                  db:Session = Depends(get_db)
                  ):

    student = db.get(models.Student, student_id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student does not exist"
        )

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        if value is None:
            raise HTTPException(
                status_code=422,
                detail = f"{key} cannot be null"
            )
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student


# Delete
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_200_OK
)
def delete_student(student_id: int, db: Session = Depends(get_db)):

    student = db.get(models.Student, student_id)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student does not exist"
        )
    db.delete(student)
    db.commit()

    return {
        "message": f"Student {student_id} deleted successfully"
    }