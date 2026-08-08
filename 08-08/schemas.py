from sqlalchemy.orm import Session
from sqlalchemy import or_
import models, schemas

def get_student_by_id(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def get_student_by_code(db: Session, student_code: str):
    return db.query(models.Student).filter(models.Student.student_code == student_code).first()

def get_student_by_email(db: Session, email: str):
    return db.query(models.Student).filter(models.Student.email == email).first()

def search_students(db: Session, keyword: str, min_age: int, max_age: int, is_active: bool, page: int, page_size: int):
    query = db.query(models.Student)
    if keyword:
        query = query.filter(
            or_(
                models.Student.full_name.ilike(f"%{keyword}%"),
                models.Student.student_code.ilike(f"%{keyword}%")
            )
        )
    if min_age is not None:
        query = query.filter(models.Student.age >= min_age)
    if max_age is not None:
        query = query.filter(models.Student.age <= max_age)
    if is_active is not None:
        query = query.filter(models.Student.is_active == is_active)

    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()
    return total, items

def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def update_student(db: Session, db_student: models.Student, update_data: schemas.StudentUpdate):
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, db_student: models.Student):
    db.delete(db_student)
    db.commit()
    return True