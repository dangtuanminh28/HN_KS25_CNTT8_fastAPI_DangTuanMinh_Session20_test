from fastapi import APIRouter, Depends, HTTPException
from models import Students, Classrooms
from database import get_db
from sqlalchemy.orm import Session
from services import get_all_students_ser, add_students_ser
from schemas import StudentCreate
router_students = APIRouter(prefix="/students", tags=["Students"])

@router_students.get("/", status_code=200)
def get_all_students(db: Session = Depends(get_db)) :
    return get_all_students_ser(db)

@router_students.post("/", status_code=201)
def add_students(students_model: StudentCreate, db: Session = Depends(get_db)) :
    return add_students_ser(students_model, db)