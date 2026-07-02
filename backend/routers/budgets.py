from fastapi import APIRouter, HTTPException
from backend.models.schemas import BudgetCreate
from backend.services import budget_service

router = APIRouter(prefix="/budgets", tags=["Presupuestos"])


@router.get("/")
def list_budgets():
    """Lista todos los presupuestos."""
    return budget_service.get_all_budgets()


@router.get("/month/{month}")
def get_budgets_by_month(month: str):
    """Obtiene presupuestos de un mes específico (formato: YYYY-MM)."""
    return budget_service.get_budgets_by_month(month)


@router.post("/", status_code=201)
def create_budget(data: BudgetCreate):
    """Crea un nuevo presupuesto mensual por categoría."""
    return budget_service.create_budget(data)


@router.put("/{budget_id}")
def update_budget(budget_id: str, data: BudgetCreate):
    """Actualiza un presupuesto existente."""
    result = budget_service.update_budget(budget_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Presupuesto no encontrado")
    return result


@router.delete("/{budget_id}")
def delete_budget(budget_id: str):
    """Elimina un presupuesto."""
    success = budget_service.delete_budget(budget_id)
    if not success:
        raise HTTPException(status_code=404, detail="Presupuesto no encontrado")
    return {"message": "Presupuesto eliminado"}


@router.get("/status/{month}")
def get_budget_status(month: str):
    """
    Estado de presupuestos para un mes.
    Incluye gasto actual, porcentaje utilizado y alertas.
    """
    return budget_service.get_budget_status(month)
