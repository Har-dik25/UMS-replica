"""
Attendance Router
Tables: attendance, attendance_summary
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client
from typing import List

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Attendance"])


# ─── Attendance ─────────────────────────────────────────────────

@router.get("/attendance")
def list_attendance(
    skip: int = 0, limit: int = 50,
    student_id: int = Query(None),
    subject_id: int = Query(None),
    date: str = Query(None),
    status: str = Query(None),
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if subject_id: filters["subject_id"] = subject_id
    if date: filters["date"] = date
    if status: filters["status"] = status
    return get_all(db, "attendance", skip, limit, filters=filters or None, order_desc=True)

@router.get("/attendance/{id}")
def get_attendance_record(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "attendance", id)

@router.post("/attendance", status_code=201)
def mark_attendance(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "attendance", data)

@router.post("/attendance/bulk", status_code=201)
def mark_bulk_attendance(records: List[dict], db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    """Mark attendance for multiple students at once."""
    from crud import _serialize
    data_list = [_serialize(r) for r in records]
    result = db.table("attendance").insert(data_list).execute()
    if not result.data:
        from fastapi import HTTPException
        raise HTTPException(status_code=500, detail="Failed to mark attendance")
    return {"data": result.data, "count": len(result.data)}

@router.put("/attendance/{id}")
def update_attendance(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "attendance", id, data)

@router.delete("/attendance/{id}")
def delete_attendance(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "attendance", id)


# ─── Attendance Summary ─────────────────────────────────────────

@router.get("/attendance-summary")
def list_attendance_summary(student_id: int = Query(None), subject_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if subject_id: filters["subject_id"] = subject_id
    return get_all(db, "attendance_summary", skip, limit, filters=filters or None)

@router.get("/attendance-summary/{id}")
def get_attendance_summary(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "attendance_summary", id)

@router.post("/attendance-summary", status_code=201)
def create_attendance_summary(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "attendance_summary", data)

@router.put("/attendance-summary/{id}")
def update_attendance_summary(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "attendance_summary", id, data)
