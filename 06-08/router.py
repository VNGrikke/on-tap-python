from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from database import get_db
from service import search_students
from schemas import PaginatedResponse, StudentResponse

student_router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

@student_router.get("/search", response_model=PaginatedResponse[StudentResponse])
def get_students_search(
    keyword: Optional[str] = None,
    min_age: Optional[int] = None,
    max_age: Optional[int] = None,
    is_active: Optional[bool] = None,
    page: int = Query(1, ge=1, description="Trang hiện tại (>= 1)"),
    page_size: int = Query(10, ge=1, le=100, description="Số lượng trên mỗi trang (1-100)"),
    db: Session = Depends(get_db)
):
    total, items = search_students(db, keyword, min_age, max_age, is_active, page, page_size)
    
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": items
    }