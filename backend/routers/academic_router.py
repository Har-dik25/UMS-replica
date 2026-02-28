"""
Academic Router
Tables: academic_years, semesters, departments, programs, courses,
        subjects, subject_prerequisites, subject_registrations, classrooms
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one, get_by_field

router = APIRouter(prefix="/api", tags=["Academic"])


# ─── Academic Years ─────────────────────────────────────────────

@router.get("/academic-years")
def list_academic_years(skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "academic_years", skip, limit)

@router.get("/academic-years/{id}")
def get_academic_year(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "academic_years", id)

@router.post("/academic-years", status_code=201)
def create_academic_year(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "academic_years", data)

@router.put("/academic-years/{id}")
def update_academic_year(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "academic_years", id, data)

@router.delete("/academic-years/{id}")
def delete_academic_year(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "academic_years", id)


# ─── Semesters ──────────────────────────────────────────────────

@router.get("/semesters")
def list_semesters(skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "semesters", skip, limit)

@router.get("/semesters/{id}")
def get_semester(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "semesters", id)

@router.post("/semesters", status_code=201)
def create_semester(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "semesters", data)

@router.put("/semesters/{id}")
def update_semester(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "semesters", id, data)

@router.delete("/semesters/{id}")
def delete_semester(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "semesters", id)


# ─── Departments ────────────────────────────────────────────────

@router.get("/departments")
def list_departments(skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "departments", skip, limit, search_columns=["name"], search_term=search)

@router.get("/departments/{id}")
def get_department(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "departments", id)

@router.post("/departments", status_code=201)
def create_department(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "departments", data)

@router.put("/departments/{id}")
def update_department(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "departments", id, data)

@router.delete("/departments/{id}")
def delete_department(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "departments", id)


# ─── Programs ───────────────────────────────────────────────────

@router.get("/programs")
def list_programs(skip: int = 0, limit: int = 50, search: str = Query(None), department_id: int = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"department_id": department_id} if department_id else None
    return get_all(db, "programs", skip, limit, filters=filters, search_columns=["name"], search_term=search)

@router.get("/programs/{id}")
def get_program(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "programs", id)

@router.post("/programs", status_code=201)
def create_program(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "programs", data)

@router.put("/programs/{id}")
def update_program(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "programs", id, data)

@router.delete("/programs/{id}")
def delete_program(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "programs", id)


# ─── Courses ────────────────────────────────────────────────────

@router.get("/courses")
def list_courses(skip: int = 0, limit: int = 50, search: str = Query(None), department_id: int = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"department_id": department_id} if department_id else None
    return get_all(db, "courses", skip, limit, filters=filters, search_columns=["name", "code"], search_term=search)

@router.get("/courses/{id}")
def get_course(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "courses", id)

@router.post("/courses", status_code=201)
def create_course(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "courses", data)

@router.put("/courses/{id}")
def update_course(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "courses", id, data)

@router.delete("/courses/{id}")
def delete_course(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "courses", id)


# ─── Subjects ───────────────────────────────────────────────────

@router.get("/subjects")
def list_subjects(skip: int = 0, limit: int = 50, search: str = Query(None), course_id: int = Query(None), semester_id: int = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if course_id: filters["course_id"] = course_id
    if semester_id: filters["semester_id"] = semester_id
    return get_all(db, "subjects", skip, limit, filters=filters or None, search_columns=["name", "code"], search_term=search)

@router.get("/subjects/{id}")
def get_subject(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "subjects", id)

@router.post("/subjects", status_code=201)
def create_subject(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "subjects", data)

@router.put("/subjects/{id}")
def update_subject(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "subjects", id, data)

@router.delete("/subjects/{id}")
def delete_subject(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "subjects", id)


# ─── Subject Prerequisites ──────────────────────────────────────

@router.get("/subject-prerequisites")
def list_subject_prerequisites(subject_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"subject_id": subject_id} if subject_id else None
    return get_all(db, "subject_prerequisites", skip, limit, filters=filters)

@router.get("/subject-prerequisites/{id}")
def get_subject_prerequisite(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "subject_prerequisites", id)

@router.post("/subject-prerequisites", status_code=201)
def create_subject_prerequisite(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "subject_prerequisites", data)

@router.delete("/subject-prerequisites/{id}")
def delete_subject_prerequisite(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "subject_prerequisites", id)


# ─── Subject Registrations ──────────────────────────────────────

@router.get("/subject-registrations")
def list_subject_registrations(student_id: int = Query(None), subject_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if subject_id: filters["subject_id"] = subject_id
    return get_all(db, "subject_registrations", skip, limit, filters=filters or None)

@router.get("/subject-registrations/{id}")
def get_subject_registration(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "subject_registrations", id)

@router.post("/subject-registrations", status_code=201)
def create_subject_registration(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "subject_registrations", data)

@router.delete("/subject-registrations/{id}")
def delete_subject_registration(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "subject_registrations", id)


# ─── Classrooms ─────────────────────────────────────────────────

@router.get("/classrooms")
def list_classrooms(skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_all(db, "classrooms", skip, limit, search_columns=["name"], search_term=search)

@router.get("/classrooms/{id}")
def get_classroom(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "classrooms", id)

@router.post("/classrooms", status_code=201)
def create_classroom(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "classrooms", data)

@router.put("/classrooms/{id}")
def update_classroom(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "classrooms", id, data)

@router.delete("/classrooms/{id}")
def delete_classroom(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "classrooms", id)
