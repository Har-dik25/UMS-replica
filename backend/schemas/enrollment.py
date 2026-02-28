from pydantic import BaseModel
from typing import Optional


# ─── Enrollment Schemas ─────────────────────────────────────────

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int
    semester: Optional[str] = None
    grade: Optional[str] = None
    status: str = "enrolled"


class EnrollmentUpdate(BaseModel):
    grade: Optional[str] = None
    status: Optional[str] = None


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    semester: Optional[str] = None
    grade: Optional[str] = None
    status: Optional[str] = None
    enrolled_at: Optional[str] = None

    class Config:
        from_attributes = True
