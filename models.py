from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

class Classrooms(Base) :
    __tablename__ = "classrooms"
    class_id = Column(Integer, primary_key=True, autoincrement=True)
    class_code = Column(String(255), nullable=False, unique=True)
    class_name = Column(String(255), nullable=False)
    students = relationship("Students", back_populates="classrooms")

class Students(Base) :
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_code = Column(String(255), nullable=False, unique=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    class_id = Column(Integer, ForeignKey("classrooms.class_id"), nullable=False)
    classrooms = relationship("Classrooms", back_populates="students")