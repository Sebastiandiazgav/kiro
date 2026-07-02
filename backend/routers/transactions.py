from fastapi import APIRouter, HTTPException, Query
from backend.models.schemas import TransactionCreate
from backend.services import transaction_service
from datetime import date
from typing import Optional

router = APIRouter(prefix="/transactions", tags=["Transacciones"])


@router.get("/")
def list_transactions(
    year: Optional[int] = None,
    month: Optional[int] = None,
    category_id: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
):
    """Lista transacciones con filtros opcionales."""
    if start_date and end_date:
        return transaction_service.get_transactions_by_date_range(start_date, end_date)
    if year and month:
        return transaction_service.get_transactions_by_month(year, month)
    if category_id:
        return transaction_service.get_transactions_by_category(category_id)
    return transaction_service.get_all_transactions()


@router.post("/", status_code=201)
def create_transaction(data: TransactionCreate):
    """Crea una nueva transacción."""
    return transaction_service.create_transaction(data)


@router.put("/{transaction_id}")
def update_transaction(transaction_id: str, data: TransactionCreate):
    """Actualiza una transacción existente."""
    result = transaction_service.update_transaction(transaction_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return result


@router.delete("/{transaction_id}")
def delete_transaction(transaction_id: str):
    """Elimina una transacción."""
    success = transaction_service.delete_transaction(transaction_id)
    if not success:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return {"message": "Transacción eliminada"}


@router.get("/balance")
def get_balance():
    """Obtiene el balance total."""
    return transaction_service.get_balance()


@router.get("/summary/{year}/{month}")
def get_monthly_summary(year: int, month: int):
    """Resumen mensual de ingresos y gastos."""
    if month < 1 or month > 12:
        raise HTTPException(status_code=400, detail="Mes inválido (1-12)")
    return transaction_service.get_monthly_summary(year, month)
