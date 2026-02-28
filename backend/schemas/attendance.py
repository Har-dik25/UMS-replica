from pydantic import BaseModel
from typing import Optional
from datetime import date


# ─── Attendance Schemas ─────────────────────────────────────────

class AttendanceCreate(BaseModel):
    student_id: int
    course_id: int
    date: date
    status: str  # present, absent, late, excused


class AttendanceUpdate(BaseModel):
    status: Optional[str] = None


class AttendanceResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    date: str
    status: str
    created_at: Optional[str] = None

    class Config:
        from_attributes = True
