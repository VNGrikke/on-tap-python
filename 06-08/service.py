from sqlalchemy.orm import Session
import models

def search_students(
    db: Session, 
    keyword: str = None, 
    min_age: int = None, 
    max_age: int = None, 
    is_active: bool = None, 
    page: int = 1, 
    page_size: int = 10
):
    query = db.query(models.Student)

    if keyword:
        query = query.filter(models.Student.name.ilike(f"%{keyword}%"))
    if min_age is not None:
        query = query.filter(models.Student.age >= min_age)
    if max_age is not None:
        query = query.filter(models.Student.age <= max_age)
    if is_active is not None:
        query = query.filter(models.Student.is_active == is_active)

    total = query.count()

    offset = (page - 1) * page_size
    items = query.offset(offset).limit(page_size).all()

    return total, items