from fastapi import FastAPI
from routers import students
from database.database import Base, engine
import models

app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(students.router)