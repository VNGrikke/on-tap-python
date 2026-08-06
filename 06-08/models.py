from database import Base
from sqlalchemy import Column, Integer, String, Boolean

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, index=True)
    age = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)