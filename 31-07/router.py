from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from database import get_db
import schemas, service

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("", response_model=schemas.ResponseAPI[schemas.StudentResponse], status_code=status.HTTP_201_CREATED)
def create_new_student(request: Request, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    # 1. Chặn trùng mã sinh viên
    if service.get_student_by_code(db, student.student_code):
        raise HTTPException(status_code=400, detail="Mã sinh viên đã tồn tại")
        
    # 2. Chặn trùng email
    if service.get_student_by_email(db, student.email):
        raise HTTPException(status_code=400, detail="Email đã tồn tại")

    # 3. Tạo sinh viên mới
    new_student = service.create_student(db, student)
    
    # 4. Trả về status 201 Created
    return schemas.ResponseAPI(
        status_code=status.HTTP_201_CREATED,
        message="Thêm sinh viên mới thành công",
        data=new_student,
        path=request.url.path
    )