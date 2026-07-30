from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import schemas, service

router = APIRouter(prefix="/students", tags=["Students"])

# 1. Lấy danh sách
@router.get("", response_model=schemas.ResponseAPI[List[schemas.StudentResponse]])
def get_list(request: Request, db: Session = Depends(get_db)):
    students = service.get_students(db)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách sinh viên thành công",
        data=students,
        path=request.url.path
    )

# 2. Tìm kiếm sinh viên theo tên
@router.get("/search", response_model=schemas.ResponseAPI[List[schemas.StudentResponse]])
def search_students(request: Request, name: str, db: Session = Depends(get_db)):
    students = service.search_students_by_name(db, name=name)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Tìm kiếm thành công",
        data=students,
        path=request.url.path
    )

# 3. Lọc sinh viên theo độ tuổi
@router.get("/filter", response_model=schemas.ResponseAPI[List[schemas.StudentResponse]])
def filter_by_age(request: Request, max_age: int, db: Session = Depends(get_db)):
    students = service.filter_students_by_max_age(db, max_age=max_age)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message=f"Lọc sinh viên có độ tuổi <= {max_age} thành công",
        data=students,
        path=request.url.path
    )

# 4. Lấy chi tiết
@router.get("/{student_id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def get_detail(request: Request, student_id: int, db: Session = Depends(get_db)):
    student = service.get_student(db, student_id=student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên")
        
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy thông tin sinh viên thành công",
        data=student,
        path=request.url.path
    )

# 5. Thêm mới
@router.post("", response_model=schemas.ResponseAPI[schemas.StudentResponse], status_code=status.HTTP_201_CREATED)
def create_new(request: Request, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    new_student = service.create_student(db, student)
    return schemas.ResponseAPI(
        status_code=status.HTTP_201_CREATED,
        message="Thêm sinh viên mới thành công",
        data=new_student,
        path=request.url.path
    )

# 6. Cập nhật
@router.put("/{student_id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def update_existing(request: Request, student_id: int, student: schemas.StudentUpdate, db: Session = Depends(get_db)):
    updated_student = service.update_student(db, student_id, student)
    if not updated_student:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên để cập nhật")
        
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Cập nhật sinh viên thành công",
        data=updated_student,
        path=request.url.path
    )

# 7. Xóa
@router.delete("/{student_id}", response_model=schemas.ResponseAPI)
def delete_existing(request: Request, student_id: int, db: Session = Depends(get_db)):
    deleted = service.delete_student(db, student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên để xóa")
        
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Xóa sinh viên thành công",
        data=None,
        path=request.url.path
    )