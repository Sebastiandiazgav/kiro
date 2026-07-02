from backend.storage.json_storage import (
    read_json, append_to_json, update_in_json, delete_from_json, find_by_id
)
from backend.models.schemas import Budget, BudgetCreate
import uuid

FILENAME = "budgets.json"


def get_all_budgets() -> list[dict]:
    """Obtiene todos los presupuestos."""
    return read_json(FILENAME)


def get_budgets_by_month(month: str) -> list[dict]:
    """Obtiene presupuestos de un mes específico (formato YYYY-MM)."""
    budgets = read_json(FILENAME)
    return [b for b in budgets if b["month"] == month]


def create_budget(data: BudgetCreate) -> dict:
    """Crea un nuevo presupuesto."""
    budget = Budget(
        id=str(uuid.uuid4()),
        **data.model_dump()
    )
    budget_dict = budget.model_dump()
    append_to_json(FILENAME, budget_dict)
    return budget_dict


def update_budget(budget_id: str, data: BudgetCreate) -> dict | None:
    """Actualiza un presupuesto existente."""
    existing = find_by_id(FILENAME, budget_id)
    if not existing:
        return None
    updated = data.model_dump()
    updated["id"] = budget_id
    update_in_json(FILENAME, budget_id, updated)
    return {**existing, **updated}


def delete_budget(budget_id: str) -> bool:
    """Elimina un presupuesto."""
    return delete_from_json(FILENAME, budget_id)


def get_budget_status(month: str) -> list[dict]:
    """
    Calcula el estado de cada presupuesto para un mes dado.
    Compara el gasto real vs el límite asignado.
    """
    from backend.storage.json_storage import read_json as _read

    budgets = get_budgets_by_month(month)
    transactions = _read("transactions.json")

    # Filtrar transacciones del mes que sean gastos
    month_expenses = [
        t for t in transactions
        if t["date"].startswith(month) and t["type"] == "gasto"
    ]

    status_list = []
    for budget in budgets:
        # Sumar gastos de la categoría
        spent = sum(
            t["amount"] for t in month_expenses
            if t["category_id"] == budget["category_id"]
        )
        percentage = (spent / budget["monthly_limit"]) * 100 if budget["monthly_limit"] > 0 else 0

        # Determinar nivel de alerta
        if percentage >= 100:
            alert = "rojo"
        elif percentage >= 80:
            alert = "amarillo"
        else:
            alert = "verde"

        status_list.append({
            "budget_id": budget["id"],
            "category_id": budget["category_id"],
            "monthly_limit": budget["monthly_limit"],
            "spent": spent,
            "remaining": budget["monthly_limit"] - spent,
            "percentage": round(percentage, 1),
            "alert": alert
        })

    return status_list
