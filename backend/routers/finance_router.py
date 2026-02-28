"""
Finance Router
Tables: fee_structure, fee_payments, payment_transactions, fines, refunds, scholarships
"""
from fastapi import APIRouter, Depends, Query
from supabase import Client

from database import get_supabase
from auth import get_current_user
from crud import get_all, get_one, create_one, update_one, delete_one

router = APIRouter(prefix="/api", tags=["Finance"])


# ─── Fee Structure ──────────────────────────────────────────────

@router.get("/fee-structure")
def list_fee_structure(
    program_id: int = Query(None),
    semester_id: int = Query(None),
    academic_year_id: int = Query(None),
    skip: int = 0, limit: int = 50,
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if program_id: filters["program_id"] = program_id
    if semester_id: filters["semester_id"] = semester_id
    if academic_year_id: filters["academic_year_id"] = academic_year_id
    return get_all(db, "fee_structure", skip, limit, filters=filters or None)

@router.get("/fee-structure/{id}")
def get_fee_structure(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "fee_structure", id)

@router.post("/fee-structure", status_code=201)
def create_fee_structure(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "fee_structure", data)

@router.put("/fee-structure/{id}")
def update_fee_structure(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "fee_structure", id, data)

@router.delete("/fee-structure/{id}")
def delete_fee_structure(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "fee_structure", id)


# ─── Fee Payments ───────────────────────────────────────────────

@router.get("/fee-payments")
def list_fee_payments(
    student_id: int = Query(None),
    status: str = Query(None),
    skip: int = 0, limit: int = 50,
    db: Client = Depends(get_supabase), user=Depends(get_current_user),
):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if status: filters["status"] = status
    return get_all(db, "fee_payments", skip, limit, filters=filters or None, order_desc=True)

@router.get("/fee-payments/{id}")
def get_fee_payment(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "fee_payments", id)

@router.post("/fee-payments", status_code=201)
def create_fee_payment(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "fee_payments", data)

@router.put("/fee-payments/{id}")
def update_fee_payment(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "fee_payments", id, data)

@router.delete("/fee-payments/{id}")
def delete_fee_payment(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "fee_payments", id)


# ─── Payment Transactions ───────────────────────────────────────

@router.get("/payment-transactions")
def list_payment_transactions(fee_payment_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"fee_payment_id": fee_payment_id} if fee_payment_id else None
    return get_all(db, "payment_transactions", skip, limit, filters=filters, order_desc=True)

@router.get("/payment-transactions/{id}")
def get_payment_transaction(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "payment_transactions", id)

@router.post("/payment-transactions", status_code=201)
def create_payment_transaction(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "payment_transactions", data)


# ─── Fines ──────────────────────────────────────────────────────

@router.get("/fines")
def list_fines(student_id: int = Query(None), status: str = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {}
    if student_id: filters["student_id"] = student_id
    if status: filters["status"] = status
    return get_all(db, "fines", skip, limit, filters=filters or None)

@router.get("/fines/{id}")
def get_fine(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "fines", id)

@router.post("/fines", status_code=201)
def create_fine(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "fines", data)

@router.put("/fines/{id}")
def update_fine(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "fines", id, data)

@router.delete("/fines/{id}")
def delete_fine(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "fines", id)


# ─── Refunds ────────────────────────────────────────────────────

@router.get("/refunds")
def list_refunds(student_id: int = Query(None), skip: int = 0, limit: int = 50, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "refunds", skip, limit, filters=filters)

@router.get("/refunds/{id}")
def get_refund(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "refunds", id)

@router.post("/refunds", status_code=201)
def create_refund(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "refunds", data)

@router.put("/refunds/{id}")
def update_refund(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "refunds", id, data)


# ─── Scholarships ───────────────────────────────────────────────

@router.get("/scholarships")
def list_scholarships(student_id: int = Query(None), skip: int = 0, limit: int = 50, search: str = Query(None), db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    filters = {"student_id": student_id} if student_id else None
    return get_all(db, "scholarships", skip, limit, filters=filters, search_columns=["name"], search_term=search)

@router.get("/scholarships/{id}")
def get_scholarship(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return get_one(db, "scholarships", id)

@router.post("/scholarships", status_code=201)
def create_scholarship(data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return create_one(db, "scholarships", data)

@router.put("/scholarships/{id}")
def update_scholarship(id: int, data: dict, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return update_one(db, "scholarships", id, data)

@router.delete("/scholarships/{id}")
def delete_scholarship(id: int, db: Client = Depends(get_supabase), user=Depends(get_current_user)):
    return delete_one(db, "scholarships", id)
