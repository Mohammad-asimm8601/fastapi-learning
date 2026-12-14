from fastapi import FastAPI

# Create an FastAPI application object
app  = FastAPI()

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

@app.post("/add")
def add(data : dict):
    num1 = data["num1"]
    num2 = data["num2"]

    return {"result": num1+num2}
