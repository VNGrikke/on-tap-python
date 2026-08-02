from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import Product
from schemas import ProductCreate, ProductUpdate

def get_all_products(db: Session):
    return db.query(Product).all()

def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()

def create_product(db: Session, data: ProductCreate):
    new_product = Product(**data.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def update_product(db: Session, db_product: Product, data: ProductUpdate):
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_product, key, value)
    
    db.commit()
    db.refresh(db_product)
    return db_product

def delete_product(db: Session, db_product: Product):
    db.delete(db_product)
    db.commit()
    return True

def search_products(db: Session, keyword: str):
    return db.query(Product).filter(
        or_(
            Product.name.ilike(f"%{keyword}%"),
            Product.category.ilike(f"%{keyword}%")
        )
    ).all()

def filter_products_by_price(db: Session, min_price: float, max_price: float):
    query = db.query(Product)
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
    return query.all()