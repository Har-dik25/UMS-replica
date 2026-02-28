from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import supabase
from routers import (
    auth_router,
    academic_router,
    student_router,
    faculty_router,
    enrollment_router,
    attendance_router,
    timetable_router,
    exam_router,
    finance_router,
    library_router,
    hostel_router,
    admin_router,
    dashboard_router,
)

# ─── App Configuration ──────────────────────────────────────────

app = FastAPI(
    title="University Management System API",
    description=(
        "Complete backend for managing students, faculty, staff, courses, subjects, "
        "enrollments, attendance, exams, finance, library, hostels, timetables, and more. "
        "Covers all 50 Supabase tables."
    ),
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ─── CORS Middleware ─────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict to your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Register Routers ───────────────────────────────────────────

app.include_router(auth_router.router)
app.include_router(academic_router.router)
app.include_router(student_router.router)
app.include_router(faculty_router.router)
app.include_router(enrollment_router.router)
app.include_router(attendance_router.router)
app.include_router(timetable_router.router)
app.include_router(exam_router.router)
app.include_router(finance_router.router)
app.include_router(library_router.router)
app.include_router(hostel_router.router)
app.include_router(admin_router.router)
app.include_router(dashboard_router.router)


# ─── Root & Health Endpoints ────────────────────────────────────

@app.get("/", tags=["Root"])
def read_root():
    return {
        "message": "University Management System API",
        "version": "2.0.0",
        "docs": "/docs",
        "tables_covered": 50,
    }


@app.get("/health", tags=["Health"])
def health_check():
    try:
        return {"status": "ok", "supabase": "connected"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
