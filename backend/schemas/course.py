from pydantic import BaseModel
from typing import Optional


# ─── Course Schemas ─────────────────────────────────────────────

class CourseCreate(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    credits: Optional[int] = None
    department_id: Optional[int] = None
    teacher_id: Optional[int] = None
    semester: Optional[str] = None
    max_students: Optional[int] = None


class CourseUpdate(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None
    description: Optional[str] = None
    credits: Optional[int] = None
    department_id: Optional[int] = None
    teacher_id: Optional[int] = None
    semester: Optional[str] = None
    max_students: Optional[int] = None


class CourseResponse(BaseModel):
    id: int
    name: str
    code: str
    description: Optional[str] = None
    credits: Optional[int] = None
    department_id: Optional[int] = None
    teacher_id: Optional[int] = None
    semester: Optional[str] = None
    max_students: Optional[int] = None
    created_at: Optional[str] = None

    class Config:
        from_attributes = True
