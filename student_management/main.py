from fastapi import FastAPI
from routers import students, auth
from database.database import Base, engine

app = FastAPI()
# Base.metadata.create_all(bind=engine)

app.include_router(students.router)
app.include_router(auth.router)