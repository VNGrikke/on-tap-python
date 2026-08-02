from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import schemas, service

router = APIRouter(prefix="/students", tags=["Students"])

# 1. GET danh sách
@router.get("", response_model=schemas.ResponseAPI[List[schemas.StudentResponse]])
def get_list(request: Request, db: Session = Depends(get_db)):
    students = service.get_all_students(db)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách sinh viên thành công",
        data=students,
        path=request.url.path
    )

# 2. GET chi tiết
@router.get("/{student_id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def get_detail(request: Request, student_id: int, db: Session = Depends(get_db)):
    student = service.get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Không tìm thấy ID sinh viên")
        
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy chi tiết thành công",
        data=student,
        path=request.url.path
    )

# 3. POST Thêm mới
@router.post("", response_model=schemas.ResponseAPI[schemas.StudentResponse], status_code=status.HTTP_201_CREATED)
def create_new(request: Request, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    if service.get_student_by_code(db, student.student_code):
        raise HTTPException(status_code=400, detail="Mã sinh viên đã tồn tại")
        
    if service.get_student_by_email(db, student.email):
        raise HTTPException(status_code=400, detail="Email đã tồn tại")
        
    new_student = service.create_student(db, student)
    return schemas.ResponseAPI(
        status_code=status.HTTP_201_CREATED,
        message="Thêm sinh viên thành công",
        data=new_student,
        path=request.url.path
    )

# 4. PUT/PATCH Cập nhật
@router.put("/{student_id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def update_existing(request: Request, student_id: int, student_data: schemas.StudentUpdate, db: Session = Depends(get_db)):
    db_student = service.get_student_by_id(db, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Không thể sửa, ID sinh viên không tồn tại")
        
    # Kiểm tra mã sinh viên bị trùng (nếu có update)
    if student_data.student_code and student_data.student_code != db_student.student_code:
        if service.get_student_by_code(db, student_data.student_code):
            raise HTTPException(status_code=400, detail="Mã sinh viên cập nhật bị trùng")

    # Kiểm tra email bị trùng (nếu có update)
    if student_data.email and student_data.email != db_student.email:
        if service.get_student_by_email(db, student_data.email):
            raise HTTPException(status_code=400, detail="Email cập nhật bị trùng")

    updated = service.update_student(db, db_student, student_data)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Cập nhật thành công",
        data=updated,
        path=request.url.path
    )

# 5. DELETE Xóa
@router.delete("/{student_id}", response_model=schemas.ResponseAPI)
def delete_existing(request: Request, student_id: int, db: Session = Depends(get_db)):
    db_student = service.get_student_by_id(db, student_id)
    if not db_student:
        raise HTTPException(status_code=404, detail="Không thể xóa, ID sinh viên không tồn tại")
        
    service.delete_student(db, db_student)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Xóa thành công",
        data=None,
        path=request.url.path
    )