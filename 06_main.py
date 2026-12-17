from fastapi import FastAPI, Depends

app = FastAPI()

def get_student_status():
    return "Active"

@app.get("/student-status")
def get_student(status : str = Depends(get_student_status)):
    return {"status": status}


def get_student_info(name : str, age: int):
    return{
        "name": name,
        "age": age
    }

@app.get("/student-info")
def student_info(info : dict = Depends(get_student_info)):
    return info


def verify_student(student_id : int):
    return{
        "student_id":student_id,
        "verified": True
    }

@app.get("/students/{student_id}/profile")
def student_profile(data : dict = Depends(verify_student)):
    return data

@app.get("/student-dashboard")
def student_dashboard(status : str = Depends(verify_student)):
    return status

def get_product(product_id: int):
    return {"product_id": product_id}

@app.get("/product/{product_id}")
def product(data : dict = Depends(get_product)):
    return data


def get_connection():
    print("Connection Open")

    try:
        yield "Connected"
    finally:
        print("Connection Closed")

@app.get("/connection")
def check_connection(db : str = Depends(get_connection)):
    return {
        "status": db
    }