from fastapi import APIRouter, Depends, Request, Query
from sqlalchemy.orm import Session
from typing import Optional
from database import get_db
import services, schemas

student_router = APIRouter(prefix="/students", tags=["Students"])
product_router = APIRouter(prefix="/products", tags=["Products"])


@student_router.get("/search", response_model=schemas.ResponseAPI[schemas.PaginatedData[schemas.StudentResponse]])
def search_students_api(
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
    paginated_data = schemas.PaginatedData(total=total, page=page, page_size=page_size, items=items)
    return schemas.ResponseAPI(status_code=200, message="Thành công", data=paginated_data, path=request.url.path)

@student_router.post("", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def create_student_api(req: schemas.StudentCreateReq, request: Request, db: Session = Depends(get_db)):
    data = services.create_student(req, db)
    return schemas.ResponseAPI(status_code=201, message="Tạo sinh viên thành công", data=data, path=request.url.path)

@student_router.get("/{id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def get_student_api(id: int, request: Request, db: Session = Depends(get_db)):
    data = services.get_student_by_id(id, db)
    return schemas.ResponseAPI(status_code=200, message="Thành công", data=data, path=request.url.path)

@student_router.put("/{id}", response_model=schemas.ResponseAPI[schemas.StudentResponse])
def update_student_api(id: int, req: schemas.StudentUpdateReq, request: Request, db: Session = Depends(get_db)):
    data = services.update_student(id, req, db)
    return schemas.ResponseAPI(status_code=200, message="Cập nhật thành công", data=data, path=request.url.path)

@student_router.delete("/{id}", response_model=schemas.ResponseAPI[None])
def delete_student_api(id: int, request: Request, db: Session = Depends(get_db)):
    services.delete_student(id, db)
    return schemas.ResponseAPI(status_code=200, message="Xóa thành công", path=request.url.path)