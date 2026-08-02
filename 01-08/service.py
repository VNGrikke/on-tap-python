from sqlalchemy.orm import Session
from models import Student
from schemas import StudentCreate, StudentUpdate

def get_all_students(db: Session):
    return db.query(Student).all()

def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()

def get_student_by_email(db: Session, email: str):
    return db.query(Student).filter(Student.email == email).first()

def get_student_by_code(db: Session, student_code: str):
    return db.query(Student).filter(Student.student_code == student_code).first()

def create_student(db: Session, data: StudentCreate):
    new_student = Student(**data.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def update_student(db: Session, db_student: Student, data: StudentUpdate):
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_student, key, value)
    
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, db_student: Student):
    db.delete(db_student)
    db.commit()
    return True