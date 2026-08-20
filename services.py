from models import Students, Classrooms
from sqlalchemy.orm import Session
from schemas import StudentCreate
from fastapi import HTTPException
def get_all_students_ser(db) :
    students = db.query(Students).all()
    classrooms = db.query(Classrooms).all()
    if not students :
        return {
            "message": "Danh sách rỗng",
            "data": None
    }

    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": students,
        "classroom" : classrooms,
        "error": None,
        "path": "/students"
    }

def add_students_ser(students_model: StudentCreate, db: Session):
    classroom = db.query(Classrooms).filter(Classrooms.class_id == students_model.class_id).first()
    if not classroom:
        raise HTTPException(
            status_code=404,
            detail={
                "statusCode": 404,
                "message": "Không tìm thấy lớp học!",
                "data": None,
                "error": "ERR-CLASS-01",
                "path": "/students"
            }
        )
    check_student_id = db.query(Students).filter(Students.student_code == students_model.student_code).first()
    if check_student_id:
        raise HTTPException(
            status_code=400,
            detail={
                "statusCode": 400,
                "message": "Mã sinh viên đã tồn tại!",
                "data": None,
                "error": "ERR-STUDENT-01",
                "path": "/students"
            }
        )
    new_student = Students(
        student_code=students_model.student_code,
        full_name=students_model.full_name,
        email=students_model.email,
        class_id=students_model.class_id
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return {
        "statusCode": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": {
            "id": new_student.id,
            "student_code": new_student.student_code,
            "full_name": new_student.full_name,
            "email": new_student.email,
            "classroom": {
                "id": classroom.class_id,
                "class_code": classroom.class_code,
                "class_name": classroom.class_name
            }
        },
        "error": None,
        "path": "/students"
    }