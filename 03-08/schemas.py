from pydantic import BaseModel, Field
from typing import Optional, Generic, TypeVar
from datetime import datetime

T = TypeVar("T")

class StudentBase(BaseModel):
    name: str
    email: str
    password: str
    sdt: str

class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True

class ResponseAPI(BaseModel, Generic[T]):
    status_code: int
    message: str
    data: Optional[T] = None
    error: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    path: str