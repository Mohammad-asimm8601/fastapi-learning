from sqlalchemy import Column, Integer, String, Boolean
from database.database import Base


class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    course = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    email = Column(String, nullable=True)



class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    