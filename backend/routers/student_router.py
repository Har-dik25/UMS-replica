"""
Student Router
Tables: students, student_profiles, student_addresses, student_documents,
        student_status_history, guardians
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one, get_by_field

router = APIRouter(prefix="/api", tags=["Students"])


# ─── Students ───────────────────────────────────────────────────

@router.get("/students")
def list_students(
    skip: int = 0, limit: int = 50,
    search: str = Query(None),
    department_id: int = Query(None),
    program_id: int = Query(None),
    status: str = Query(None),
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if department_id: filters["department_id"] = department_id
    if program_id: filters["program_id"] = program_id
    if status: filters["status"] = status
    return get_all(db, "students", skip, limit, filters=filters or None,
                   search_columns=["first_name", "last_name", "email", "enrollment_number"], search_term=search)

@router.get("/students/{id}")
def get_student(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "students", id)

@router.post("/students", status_code=201)
def create_student(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "students", data)

@router.put("/students/{id}")
def update_student(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "students", id, data)

@router.delete("/students/{id}")
def delete_student(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "students", id)


# ─── Student Profiles ───────────────────────────────────────────

@router.get("/student-profiles")
def list_student_profiles(student_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "student_profiles", skip, limit, filters=filters)

@router.get("/student-profiles/{id}")
def get_student_profile(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "student_profiles", id)

@router.post("/student-profiles", status_code=201)
def create_student_profile(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "student_profiles", data)

@router.put("/student-profiles/{id}")
def update_student_profile(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "student_profiles", id, data)

@router.delete("/student-profiles/{id}")
def delete_student_profile(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "student_profiles", id)


# ─── Student Addresses ──────────────────────────────────────────

@router.get("/student-addresses")
def list_student_addresses(student_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "student_addresses", skip, limit, filters=filters)

@router.get("/student-addresses/{id}")
def get_student_address(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "student_addresses", id)

@router.post("/student-addresses", status_code=201)
def create_student_address(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "student_addresses", data)

@router.put("/student-addresses/{id}")
def update_student_address(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "student_addresses", id, data)

@router.delete("/student-addresses/{id}")
def delete_student_address(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "student_addresses", id)


# ─── Student Documents ──────────────────────────────────────────

@router.get("/student-documents")
def list_student_documents(student_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "student_documents", skip, limit, filters=filters)

@router.get("/student-documents/{id}")
def get_student_document(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "student_documents", id)

@router.post("/student-documents", status_code=201)
def create_student_document(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "student_documents", data)

@router.put("/student-documents/{id}")
def update_student_document(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "student_documents", id, data)

@router.delete("/student-documents/{id}")
def delete_student_document(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "student_documents", id)


# ─── Student Status History ─────────────────────────────────────

@router.get("/student-status-history")
def list_student_status_history(student_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "student_status_history", skip, limit, filters=filters, order_desc=True)

@router.get("/student-status-history/{id}")
def get_student_status_entry(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "student_status_history", id)

@router.post("/student-status-history", status_code=201)
def create_student_status_entry(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "student_status_history", data)


# ─── Guardians ──────────────────────────────────────────────────

@router.get("/guardians")
def list_guardians(student_id: int = Query(None), skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "guardians", skip, limit, filters=filters, search_columns=["name", "phone"], search_term=search)

@router.get("/guardians/{id}")
def get_guardian(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "guardians", id)

@router.post("/guardians", status_code=201)
def create_guardian(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "guardians", data)

@router.put("/guardians/{id}")
def update_guardian(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "guardians", id, data)

@router.delete("/guardians/{id}")
def delete_guardian(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "guardians", id)
