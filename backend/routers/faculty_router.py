"""
Faculty & Staff Router
Tables: faculty, faculty_profiles, staff, staff_roles, designations
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Faculty & Staff"])


# ─── Faculty ────────────────────────────────────────────────────

@router.get("/faculty")
def list_faculty(
    skip: int = 0, limit: int = 50,
    search: str = Query(None),
    department_id: int = Query(None),
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {"department_id": department_id} if department_id else None
    return get_all(db, "faculty", skip, limit, filters=filters,
                   search_columns=["first_name", "last_name", "email"], search_term=search)

@router.get("/faculty/{id}")
def get_faculty_member(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "faculty", id)

@router.post("/faculty", status_code=201)
def create_faculty(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "faculty", data)

@router.put("/faculty/{id}")
def update_faculty(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "faculty", id, data)

@router.delete("/faculty/{id}")
def delete_faculty(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "faculty", id)


# ─── Faculty Profiles ───────────────────────────────────────────

@router.get("/faculty-profiles")
def list_faculty_profiles(faculty_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"faculty_id": faculty_id} if faculty_id else None
    return get_all(db, "faculty_profiles", skip, limit, filters=filters)

@router.get("/faculty-profiles/{id}")
def get_faculty_profile(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "faculty_profiles", id)

@router.post("/faculty-profiles", status_code=201)
def create_faculty_profile(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "faculty_profiles", data)

@router.put("/faculty-profiles/{id}")
def update_faculty_profile(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "faculty_profiles", id, data)

@router.delete("/faculty-profiles/{id}")
def delete_faculty_profile(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "faculty_profiles", id)


# ─── Staff ──────────────────────────────────────────────────────

@router.get("/staff")
def list_staff(skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "staff", skip, limit, search_columns=["name", "email"], search_term=search)

@router.get("/staff/{id}")
def get_staff_member(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "staff", id)

@router.post("/staff", status_code=201)
def create_staff(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "staff", data)

@router.put("/staff/{id}")
def update_staff(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "staff", id, data)

@router.delete("/staff/{id}")
def delete_staff(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "staff", id)


# ─── Staff Roles ────────────────────────────────────────────────

@router.get("/staff-roles")
def list_staff_roles(skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "staff_roles", skip, limit)

@router.get("/staff-roles/{id}")
def get_staff_role(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "staff_roles", id)

@router.post("/staff-roles", status_code=201)
def create_staff_role(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "staff_roles", data)

@router.delete("/staff-roles/{id}")
def delete_staff_role(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "staff_roles", id)


# ─── Designations ───────────────────────────────────────────────

@router.get("/designations")
def list_designations(skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "designations", skip, limit)

@router.get("/designations/{id}")
def get_designation(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "designations", id)

@router.post("/designations", status_code=201)
def create_designation(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "designations", data)

@router.put("/designations/{id}")
def update_designation(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "designations", id, data)

@router.delete("/designations/{id}")
def delete_designation(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "designations", id)
