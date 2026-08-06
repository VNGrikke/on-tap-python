from typing import List, Generic, TypeVar, Optional
from pydantic import BaseModel, Field

T = TypeVar('T')

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    is_active: bool

    class Config:
        from_attributes = True

class PaginatedResponse(BaseModel, Generic[T]):
    total: int
    page: int
    page_size: int
    items: List[T]