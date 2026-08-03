from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import schemas, service

router = APIRouter(prefix="/students", tags=["Students"])

# 1. Lấy danh sách sinh viên
@router.get("", response_model=schemas.ResponseAPI[List[schemas.StudentResponse]])
def get_list(request: Request, db: Session = Depends(get_db)):
    students = service.get_students(db)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách thành công",
        data=students,
        path=request.url.path
    )

# 2. Lấy chi tiết sinh viên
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