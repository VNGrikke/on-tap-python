from fastapi import APIRouter, Depends, HTTPException, status, Request, Query
from sqlalchemy.orm import Session
from typing import Optional
from database import get_db
import schemas, services

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/search", response_model=schemas.ResponseAPI[schemas.PaginatedData[schemas.StudentResponse]])
def get_students(
    request: Request,
    keyword: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None,
    is_active: Optional[bool] = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    total, items = services.search_students(db, keyword, min_age, max_age, is_active, page, page_size)
    data = schemas.PaginatedData(total=total, page=page, page_size=page_size, items=items)
    return schemas.ResponseAPI(status_code=200, message="Thành công", data=data, path=request.url.path)

@router.post("", response_model=schemas.ResponseAPI[schemas.StudentResponse], status_code=status.HTTP_201_CREATED)
def create_student(request: Request, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    if services.get_student_by_code(db, student.student_code):
        raise HTTPException(status_code=400, detail="Mã sinh viên đã tồn tại")
    if services.get_student_by_email(db, student.email):
        raise HTTPException(status_code=400, detail="Email đã tồn tại")
    
    new_student = services.create_student(db, student)
    return schemas.ResponseAPI(status_code=201, message="Tạo sinh viên thành công", data=new_student, path=request.url.path)

@router.get("/{student_id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def get_student(request: Request, student_id: int, db: Session = Depends(get_db)):
    student = services.get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")
    return schemas.ResponseAPI(status_code=200, message="Thành công", data=student, path=request.url.path)

@router.put("/{student_id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def update_student(request: Request, student_id: int, student_data: schemas.StudentUpdate, db: Session = Depends(get_db)):
    db_student = services.get_student_by_id(db, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")
        
    if student_data.student_code and student_data.student_code != db_student.student_code:
        if services.get_student_by_code(db, student_data.student_code):
            raise HTTPException(status_code=400, detail="Mã sinh viên đã tồn tại")
    if student_data.email and student_data.email != db_student.email:
        if services.get_student_by_email(db, student_data.email):
            raise HTTPException(status_code=400, detail="Email đã tồn tại")

    updated = services.update_student(db, db_student, student_data)
    return schemas.ResponseAPI(status_code=200, message="Cập nhật thành công", data=updated, path=request.url.path)

@router.delete("/{student_id}", response_model=schemas.ResponseAPI)
def delete_student(request: Request, student_id: int, db: Session = Depends(get_db)):
    db_student = services.get_student_by_id(db, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")
    services.delete_student(db, db_student)
    return schemas.ResponseAPI(status_code=200, message="Xóa thành công", path=request.url.path)