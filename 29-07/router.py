from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import List
from database import get_db
import schemas, service

router = APIRouter(prefix="/books", tags=["Books"])

# 1. Lấy danh sách sách
@router.get("", response_model=schemas.ResponseAPI[List[schemas.BookResponse]])
def get_list(request: Request, db: Session = Depends(get_db)):
    books = service.get_books(db)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách thành công",
        data=books,
        path=request.url.path
    )

# 6. Tìm kiếm sách
@router.get("/search", response_model=schemas.ResponseAPI[List[schemas.BookResponse]])
def search_books(request: Request, title: str, db: Session = Depends(get_db)):
    books = service.search_books_by_title(db, title=title)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Tìm kiếm thành công",
        data=books,
        path=request.url.path
    )

# 7. Lọc theo thể loại
@router.get("/category/{category}", response_model=schemas.ResponseAPI[List[schemas.BookResponse]])
def get_by_category(request: Request, category: str, db: Session = Depends(get_db)):
    books = service.get_books_by_category(db, category)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message=f"Lấy danh sách thể loại '{category}' thành công",
        data=books,
        path=request.url.path
    )

# 2. Lấy chi tiết sách
@router.get("/{book_id}", response_model=schemas.ResponseAPI[schemas.BookResponse])
def get_detail(request: Request, book_id: int, db: Session = Depends(get_db)):
    book = service.get_book(db, book_id=book_id)
    if not book:
        # Ném lỗi với format chuẩn (Cần cấu hình thêm Exception Handler ở main.py nếu muốn đồng bộ hoàn toàn)
        raise HTTPException(status_code=404, detail="Không tìm thấy sách")
        
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy thông tin sách thành công",
        data=book,
        path=request.url.path
    )

# 3. Thêm sách mới
@router.post("", response_model=schemas.ResponseAPI[schemas.BookResponse], status_code=status.HTTP_201_CREATED)
def create_new(request: Request, book: schemas.BookCreate, db: Session = Depends(get_db)):
    new_book = service.create_book(db, book)
    return schemas.ResponseAPI(
        status_code=status.HTTP_201_CREATED,
        message="Thêm sách mới thành công",
        data=new_book,
        path=request.url.path
    )

# 4. Cập nhật sách
@router.put("/{book_id}", response_model=schemas.ResponseAPI[schemas.BookResponse])
def update_existing(request: Request, book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db)):
    updated_book = service.update_book(db, book_id, book)
    if not updated_book:
        raise HTTPException(status_code=404, detail="Không tìm thấy sách để cập nhật")
        
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Cập nhật sách thành công",
        data=updated_book,
        path=request.url.path
    )

# 5. Xóa sách
@router.delete("/{book_id}", response_model=schemas.ResponseAPI)
def delete_existing(request: Request, book_id: int, db: Session = Depends(get_db)):
    deleted = service.delete_book(db, book_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Không tìm thấy sách để xóa")
        
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Xóa sách thành công",
        data=None,
        path=request.url.path
    )