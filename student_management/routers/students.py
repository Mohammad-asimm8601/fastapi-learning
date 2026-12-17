from fastapi import APIRouter, status, HTTPException, Depends
from pydantic import BaseModel

router = APIRouter(
    prefix= "/students",
    tags= ["Students"]
)

class Student(BaseModel):
    name: str
    course: str
    age:int

students = {}

def verify_student(student_id: int):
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
def create_student(student_id: int, data: Student):

    if student_id in students:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student ID already exists"
        )

    students[student_id] = data.model_dump()

    return {
        "message": "Successfully created",
        "student_id": student_id
    }

# Retrieve 
class StudentResponse(BaseModel):
    student_id: int
    name: str
    course: str
    age: int

@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    status_code=status.HTTP_200_OK
)
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return {
        "student_id": student_id,
        **students[student_id]
    }


# replace 

@router.put(
    "/{student_id}",
    status_code=status.HTTP_200_OK
)
def update_student(student_id: int, data: Student):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student does not exist"
        )

    students[student_id] = data.model_dump()

    return {
        "message": "Student updated successfully"
    }

# Update
class StudentUpdate(BaseModel):
    name: str | None = None
    course: str | None = None
    age: int | None = None

@router.patch(
    "/{student_id}",
    status_code=status.HTTP_200_OK
)

def patch_student(student_id: int, data: StudentUpdate):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student does not exist"
        )

    students[student_id].update(
        data.model_dump(exclude_unset=True)
    )

    return {
        "message": "Student updated successfully"
    }


# Delete
@router.delete(
    "/{student_id}",
    status_code=status.HTTP_200_OK
)
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student does not exist"
        )

    students.pop(student_id)

    return {
        "message": f"Student {student_id} deleted successfully"
    }