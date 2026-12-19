from sqlalchemy import Column, Integer, String
from database.database import Base


class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    course = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
