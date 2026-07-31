from sqlalchemy.orm import Session
from models import Student
from schemas import StudentCreate

def get_student_by_code(db: Session, student_code: str):
    return db.query(Student).filter(Student.student_code == student_code).first()

def get_student_by_email(db: Session, email: str):
    return db.query(Student).filter(Student.email == email).first()

def create_student(db: Session, student: StudentCreate):
    db_student = Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student