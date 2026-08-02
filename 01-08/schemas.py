from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Generic, TypeVar, List
from datetime import datetime

T = TypeVar("T")

class ResponseAPI(BaseModel, Generic[T]):
    status_code: int
    message: str
    data: Optional[T] = None
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    path: str

class StudentBase(BaseModel):
    student_code: str = Field(..., min_length=1, json_schema_extra={"strip_whitespace": True})
    full_name: str = Field(..., min_length=1, json_schema_extra={"strip_whitespace": True})
    email: EmailStr
    age: int = Field(..., ge=18, le=60)
    is_active: bool = Field(default=True)

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    student_code: Optional[str] = Field(None, min_length=1)
    full_name: Optional[str] = Field(None, min_length=1)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=18, le=60)
    is_active: Optional[bool] = None

class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True