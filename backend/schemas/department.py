from pydantic import BaseModel
from typing import Optional


# ─── Department Schemas ─────────────────────────────────────────

class DepartmentCreate(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    head_of_department: Optional[str] = None


class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None
    description: Optional[str] = None
    head_of_department: Optional[str] = None


class DepartmentResponse(BaseModel):
    id: int
    name: str
    code: str
    description: Optional[str] = None
    head_of_department: Optional[str] = None
    created_at: Optional[str] = None

    class Config:
        from_attributes = True
