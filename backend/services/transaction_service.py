from backend.storage.json_storage import (
    read_json, append_to_json, update_in_json, delete_from_json, find_by_id
)
from backend.models.schemas import Transaction, TransactionCreate
from datetime import date
import uuid

FILENAME = "transactions.json"


def get_all_transactions() -> list[dict]:
    """Obtiene todas las transacciones."""
    return read_json(FILENAME)


def get_transactions_by_month(year: int, month: int) -> list[dict]:
    """Obtiene transacciones filtradas por mes."""
    transactions = read_json(FILENAME)
    return [
        t for t in transactions
        if t["date"].startswith(f"{year:04d}-{month:02d}")
    ]


def get_transactions_by_category(category_id: str) -> list[dict]:
    """Obtiene transacciones filtradas por categoría."""
    transactions = read_json(FILENAME)
    return [t for t in transactions if t["category_id"] == category_id]


def get_transactions_by_date_range(start: date, end: date) -> list[dict]:
    """Obtiene transacciones dentro de un rango de fechas."""
    transactions = read_json(FILENAME)
    return [
        t for t in transactions
        if start.isoformat() <= t["date"] <= end.isoformat()
    ]


def create_transaction(data: TransactionCreate) -> dict:
    """Crea una nueva transacción."""
    transaction = Transaction(
        id=str(uuid.uuid4()),
        **data.model_dump()
    )
    transaction_dict = transaction.model_dump()
    transaction_dict["date"] = transaction_dict["date"].isoformat()
    append_to_json(FILENAME, transaction_dict)
    return transaction_dict


def update_transaction(transaction_id: str, data: TransactionCreate) -> dict | None:
    """Actualiza una transacción existente."""
    existing = find_by_id(FILENAME, transaction_id)
    if not existing:
        return None
    updated = data.model_dump()
    updated["date"] = updated["date"].isoformat()
    updated["id"] = transaction_id
    update_in_json(FILENAME, transaction_id, updated)
    return {**existing, **updated}


def delete_transaction(transaction_id: str) -> bool:
    """Elimina una transacción."""
    return delete_from_json(FILENAME, transaction_id)


def get_balance() -> dict:
    """Calcula el balance total (ingresos - gastos)."""
    transactions = read_json(FILENAME)
    total_income = sum(t["amount"] for t in transactions if t["type"] == "ingreso")
    total_expenses = sum(t["amount"] for t in transactions if t["type"] == "gasto")
    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": total_income - total_expenses
    }


def get_monthly_summary(year: int, month: int) -> dict:
    """Resumen mensual: ingresos, gastos y balance."""
    transactions = get_transactions_by_month(year, month)
    total_income = sum(t["amount"] for t in transactions if t["type"] == "ingreso")
    total_expenses = sum(t["amount"] for t in transactions if t["type"] == "gasto")
    return {
        "year": year,
        "month": month,
        "total_income": total_income,
        "total_expenses": total_expenses,
        "balance": total_income - total_expenses,
        "transaction_count": len(transactions)
    }
