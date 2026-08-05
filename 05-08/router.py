from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from database import get_db
import schemas, service

router = APIRouter(prefix="/students", tags=["Students"])

# API PUT/PATCH (Cập nhật sinh viên)
@router.put("/{student_id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def update_existing_student(request: Request, student_id: int, student: schemas.StudentUpdate, db: Session = Depends(get_db)):
    try:
        updated_student, error_msg = service.update_student(db, student_id, student)
        
        if error_msg:
            if error_msg == "Không tìm thấy sinh viên":
                raise HTTPException(status_code=404, detail=error_msg)
            else: # Các lỗi trùng lặp dữ liệu
                raise HTTPException(status_code=400, detail=error_msg)
                
        return schemas.ResponseAPI(
            status_code=status.HTTP_200_OK,
            message="Cập nhật thông tin sinh viên thành công",
            data=updated_student,
            path=request.url.path
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# API DELETE (Xóa sinh viên)
@router.delete("/{student_id}", response_model=schemas.ResponseAPI)
def delete_existing_student(request: Request, student_id: int, db: Session = Depends(get_db)):
    try:
        deleted = service.delete_student(db, student_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Không tìm thấy sinh viên để xóa")
            
        return schemas.ResponseAPI(
            status_code=status.HTTP_200_OK,
            message="Xóa sinh viên thành công",
            data=None,
            path=request.url.path
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))