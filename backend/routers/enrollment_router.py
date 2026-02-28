"""
Enrollment & Grades Router
Tables: enrollments, grades, results, transcripts
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Enrollments & Grades"])


# ─── Enrollments ────────────────────────────────────────────────

@router.get("/enrollments")
def list_enrollments(
    skip: int = 0, limit: int = 50,
    student_id: int = Query(None),
    course_id: int = Query(None),
    semester_id: int = Query(None),
    status: str = Query(None),
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if course_id: filters["course_id"] = course_id
    if semester_id: filters["semester_id"] = semester_id
    if status: filters["status"] = status
    return get_all(db, "enrollments", skip, limit, filters=filters or None)

@router.get("/enrollments/{id}")
def get_enrollment(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "enrollments", id)

@router.post("/enrollments", status_code=201)
def create_enrollment(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "enrollments", data)

@router.put("/enrollments/{id}")
def update_enrollment(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "enrollments", id, data)

@router.delete("/enrollments/{id}")
def delete_enrollment(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "enrollments", id)


# ─── Grades ─────────────────────────────────────────────────────

@router.get("/grades")
def list_grades(student_id: int = Query(None), subject_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if subject_id: filters["subject_id"] = subject_id
    return get_all(db, "grades", skip, limit, filters=filters or None)

@router.get("/grades/{id}")
def get_grade(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "grades", id)

@router.post("/grades", status_code=201)
def create_grade(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "grades", data)

@router.put("/grades/{id}")
def update_grade(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "grades", id, data)

@router.delete("/grades/{id}")
def delete_grade(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "grades", id)


# ─── Results ────────────────────────────────────────────────────

@router.get("/results")
def list_results(student_id: int = Query(None), exam_id: int = Query(None), semester_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if exam_id: filters["exam_id"] = exam_id
    if semester_id: filters["semester_id"] = semester_id
    return get_all(db, "results", skip, limit, filters=filters or None)

@router.get("/results/{id}")
def get_result(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "results", id)

@router.post("/results", status_code=201)
def create_result(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "results", data)

@router.put("/results/{id}")
def update_result(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "results", id, data)

@router.delete("/results/{id}")
def delete_result(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "results", id)


# ─── Transcripts ────────────────────────────────────────────────

@router.get("/transcripts")
def list_transcripts(student_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "transcripts", skip, limit, filters=filters)

@router.get("/transcripts/{id}")
def get_transcript(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "transcripts", id)

@router.post("/transcripts", status_code=201)
def create_transcript(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "transcripts", data)

@router.delete("/transcripts/{id}")
def delete_transcript(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "transcripts", id)
