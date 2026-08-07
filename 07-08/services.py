from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException
import models, schemas

def search_students(db: Session, keyword: str, min_age: int, max_age: int, is_active: bool, page: int, page_size: int):
    query = db.query(models.Student)
    
    if keyword:
        query = query.filter(
            (models.Student.full_name.ilike(f"%{keyword}%")) | 
            (models.Student.student_code.ilike(f"%{keyword}%"))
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

def get_student_by_id(id: int, db: Session):
    student = db.query(models.Student).filter(models.Student.id == id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")
    return student

def search_students(db: Session, keyword: str, min_age: int, max_age: int, is_active: bool, page: int, page_size: int):
    query = db.query(models.Student)
    if keyword:
        query = query.filter(or_(
            models.Student.full_name.ilike(f"%{keyword}%"),
            models.Student.student_code.ilike(f"%{keyword}%")
        ))
    if min_age is not None:
        query = query.filter(models.Student.age >= min_age)
    if max_age is not None:
        query = query.filter(models.Student.age <= max_age)
    if is_active is not None:
        query = query.filter(models.Student.is_active == is_active)

    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()
    return total, items

def update_student(id: int, req: schemas.StudentUpdateReq, db: Session):
    student = get_student_by_id(id, db)
    for key, value in req.model_dump(exclude_unset=True).items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student

def delete_student(id: int, db: Session):
    student = get_student_by_id(id, db)
    db.delete(student)
    db.commit()