"""
Dashboard Router — Aggregated stats across all major tables.
"""
from fastapi import APIRouter, Depends
from supabase import Client

from database import get_supabase
from auth import get_current_user

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


def _count(db: Client, table: str) -> int:
    """Get a count of rows in a table."""
    try:
        result = db.table(table).select("id", count="exact").limit(0).execute()
        return result.count or 0
    except Exception:
        return 0


@router.get("/stats")
def get_dashboard_stats(db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    """Get counts across all major tables."""
    tables = [
        "students", "faculty", "staff", "departments", "programs",
        "courses", "subjects", "enrollments", "attendance",
        "exams", "books", "hostels", "fee_payments", "scholarships",
    ]
    stats = {f"total_{t}": _count(db, t) for t in tables}
    return stats


@router.get("/recent-students")
def get_recent_students(db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    """Get the 10 most recently added students."""
    result = db.table("students").select("*").order("id", desc=True).limit(10).execute()
    return {"data": result.data}


@router.get("/recent-enrollments")
def get_recent_enrollments(db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    """Get the 10 most recent enrollments."""
    result = db.table("enrollments").select("*").order("id", desc=True).limit(10).execute()
    return {"data": result.data}


@router.get("/recent-fee-payments")
def get_recent_fee_payments(db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    """Get the 10 most recent fee payments."""
    result = db.table("fee_payments").select("*").order("id", desc=True).limit(10).execute()
    return {"data": result.data}


@router.get("/recent-audit-logs")
def get_recent_audit_logs(db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    """Get the 10 most recent audit log entries."""
    result = db.table("audit_logs").select("*").order("id", desc=True).limit(10).execute()
    return {"data": result.data}
