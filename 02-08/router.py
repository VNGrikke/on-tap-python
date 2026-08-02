from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
import schemas, service

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("", response_model=schemas.ResponseAPI[List[schemas.ProductResponse]])
def get_list(request: Request, db: Session = Depends(get_db)):
    products = service.get_all_products(db)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách sản phẩm thành công",
        data=products,
        path=request.url.path
    )

@router.get("/search", response_model=schemas.ResponseAPI[List[schemas.ProductResponse]])
def search(request: Request, q: str, db: Session = Depends(get_db)):
    products = service.search_products(db, keyword=q)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message=f"Kết quả tìm kiếm cho: '{q}'",
        data=products,
        path=request.url.path
    )

@router.get("/filter", response_model=schemas.ResponseAPI[List[schemas.ProductResponse]])
def filter_price(request: Request, min_price: Optional[float] = None, max_price: Optional[float] = None, db: Session = Depends(get_db)):
    if min_price is None and max_price is None:
        raise HTTPException(status_code=400, detail="Vui lòng cung cấp min_price hoặc max_price")
        
    products = service.filter_products_by_price(db, min_price, max_price)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lọc sản phẩm theo giá thành công",
        data=products,
        path=request.url.path
    )

@router.get("/{product_id}", response_model=schemas.ResponseAPI[schemas.ProductResponse])
def get_detail(request: Request, product_id: int, db: Session = Depends(get_db)):
    product = service.get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Lấy chi tiết sản phẩm thành công",
        data=product,
        path=request.url.path
    )

@router.post("", response_model=schemas.ResponseAPI[schemas.ProductResponse], status_code=status.HTTP_201_CREATED)
def create_new(request: Request, product: schemas.ProductCreate, db: Session = Depends(get_db)):
    new_product = service.create_product(db, product)
    return schemas.ResponseAPI(
        status_code=status.HTTP_201_CREATED,
        message="Thêm sản phẩm thành công",
        data=new_product,
        path=request.url.path
    )

@router.put("/{product_id}", response_model=schemas.ResponseAPI[schemas.ProductResponse])
def update_existing(request: Request, product_id: int, product_data: schemas.ProductUpdate, db: Session = Depends(get_db)):
    db_product = service.get_product_by_id(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Không thể sửa, ID sản phẩm không tồn tại")
        
    updated = service.update_product(db, db_product, product_data)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Cập nhật sản phẩm thành công",
        data=updated,
        path=request.url.path
    )

@router.delete("/{product_id}", response_model=schemas.ResponseAPI)
def delete_existing(request: Request, product_id: int, db: Session = Depends(get_db)):
    db_product = service.get_product_by_id(db, product_id)
    if not db_product:
        raise HTTPException(status_code=404, detail="Không thể xóa, ID sản phẩm không tồn tại")
        
    service.delete_product(db, db_product)
    return schemas.ResponseAPI(
        status_code=status.HTTP_200_OK,
        message="Xóa sản phẩm thành công",
        data=None,
        path=request.url.path
    )