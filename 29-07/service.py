from sqlalchemy.orm import Session
from models import Book
from schemas import BookCreate, BookUpdate

def get_books(db: Session):
    return db.query(Book).all()

def get_book(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def create_book(db: Session, book: BookCreate):
    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def update_book(db: Session, book_id: int, book_data: BookUpdate):
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if db_book:
        update_data = book_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_book, key, value)
        db.commit()
        db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if db_book:
        db.delete(db_book)
        db.commit()
    return db_book

def search_books_by_title(db: Session, title: str):
    return db.query(Book).filter(Book.title.ilike(f"%{title}%")).all()

def get_books_by_category(db: Session, category: str):
    return db.query(Book).filter(Book.category == category).all()