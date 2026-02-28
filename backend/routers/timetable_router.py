"""
Timetable Router
Tables: timetable, timetable_slots
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Timetable"])


# ─── Timetable ──────────────────────────────────────────────────

@router.get("/timetable")
def list_timetable(
    course_id: int = Query(None),
    semester_id: int = Query(None),
    faculty_id: int = Query(None),
    day: str = Query(None),
    skip: int = 0, limit: int = 50,
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if course_id: filters["course_id"] = course_id
    if semester_id: filters["semester_id"] = semester_id
    if faculty_id: filters["faculty_id"] = faculty_id
    if day: filters["day"] = day
    return get_all(db, "timetable", skip, limit, filters=filters or None)

@router.get("/timetable/{id}")
def get_timetable_entry(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "timetable", id)

@router.post("/timetable", status_code=201)
def create_timetable_entry(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "timetable", data)

@router.put("/timetable/{id}")
def update_timetable_entry(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "timetable", id, data)

@router.delete("/timetable/{id}")
def delete_timetable_entry(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "timetable", id)


# ─── Timetable Slots ────────────────────────────────────────────

@router.get("/timetable-slots")
def list_timetable_slots(skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "timetable_slots", skip, limit)

@router.get("/timetable-slots/{id}")
def get_timetable_slot(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "timetable_slots", id)

@router.post("/timetable-slots", status_code=201)
def create_timetable_slot(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "timetable_slots", data)

@router.put("/timetable-slots/{id}")
def update_timetable_slot(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "timetable_slots", id, data)

@router.delete("/timetable-slots/{id}")
def delete_timetable_slot(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "timetable_slots", id)
