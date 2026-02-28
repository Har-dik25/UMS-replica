from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date


# ─── Teacher Schemas ────────────────────────────────────────────

class TeacherCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    department_id: Optional[int] = None
    specialization: Optional[str] = None
    hire_date: Optional[date] = None
    status: str = "active"


class TeacherUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    department_id: Optional[int] = None
    specialization: Optional[str] = None
    hire_date: Optional[date] = None
    status: Optional[str] = None


class TeacherResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    phone: Optional[str] = None
    department_id: Optional[int] = None
    specialization: Optional[str] = None
    hire_date: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[str] = None

    class Config:
        from_attributes = True
