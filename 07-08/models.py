from database import Base, engine
from sqlalchemy import Column, Integer, Float, String, Boolean

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    student_code = Column(String(20), unique=True, index=True, nullable=False)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    phone = Column(String(15), nullable=True)
    age = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)

# Khởi tạo bảng
Base.metadata.create_all(bind=engine)