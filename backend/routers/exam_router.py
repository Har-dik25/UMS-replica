"""
Exam Router
Tables: exams, exam_schedules, exam_centers
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Exams"])


# ─── Exams ──────────────────────────────────────────────────────

@router.get("/exams")
def list_exams(
    skip: int = 0, limit: int = 50,
    search: str = Query(None),
    semester_id: int = Query(None),
    academic_year_id: int = Query(None),
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if semester_id: filters["semester_id"] = semester_id
    if academic_year_id: filters["academic_year_id"] = academic_year_id
    return get_all(db, "exams", skip, limit, filters=filters or None, search_columns=["name"], search_term=search)

@router.get("/exams/{id}")
def get_exam(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "exams", id)

@router.post("/exams", status_code=201)
def create_exam(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "exams", data)

@router.put("/exams/{id}")
def update_exam(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "exams", id, data)

@router.delete("/exams/{id}")
def delete_exam(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "exams", id)


# ─── Exam Schedules ─────────────────────────────────────────────

@router.get("/exam-schedules")
def list_exam_schedules(exam_id: int = Query(None), subject_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if exam_id: filters["exam_id"] = exam_id
    if subject_id: filters["subject_id"] = subject_id
    return get_all(db, "exam_schedules", skip, limit, filters=filters or None)

@router.get("/exam-schedules/{id}")
def get_exam_schedule(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "exam_schedules", id)

@router.post("/exam-schedules", status_code=201)
def create_exam_schedule(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "exam_schedules", data)

@router.put("/exam-schedules/{id}")
def update_exam_schedule(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "exam_schedules", id, data)

@router.delete("/exam-schedules/{id}")
def delete_exam_schedule(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "exam_schedules", id)


# ─── Exam Centers ───────────────────────────────────────────────

@router.get("/exam-centers")
def list_exam_centers(skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "exam_centers", skip, limit, search_columns=["name"], search_term=search)

@router.get("/exam-centers/{id}")
def get_exam_center(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "exam_centers", id)

@router.post("/exam-centers", status_code=201)
def create_exam_center(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "exam_centers", data)

@router.put("/exam-centers/{id}")
def update_exam_center(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "exam_centers", id, data)

@router.delete("/exam-centers/{id}")
def delete_exam_center(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "exam_centers", id)
