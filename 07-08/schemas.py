from typing import Generic, TypeVar, Optional, List
from pydantic import BaseModel, Field, EmailStr
from datetime import datetime

T = TypeVar('T')

class ResponseAPI(BaseModel, Generic[T]):
    status_code: int
    message: str
    data: Optional[T] = None
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now) 
    path: str

class PaginatedData(BaseModel, Generic[T]):
    total: int
    page: int
    page_size: int
    items: List[T]


# --- STUDENT SCHEMAS ---
class StudentBase(BaseModel):
    student_code: str = Field(..., min_length=3, max_length=20)
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: Optional[str] = Field(None, max_length=15)
    age: int = Field(..., gt=0, le=120)
    is_active: bool = True

class StudentCreateReq(StudentBase):
    password: str = Field(..., min_length=6)

class StudentUpdateReq(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=15)
    age: Optional[int] = Field(None, gt=0, le=120)
    is_active: Optional[bool] = None

class StudentResponse(StudentBase):
    id: int
    class Config:
        from_attributes = True