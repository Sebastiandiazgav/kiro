import requests
from typing import Optional
from datetime import date

BASE_URL = "http://localhost:8000/api"


def _handle_response(response):
    """Maneja la respuesta HTTP."""
    if response.status_code >= 400:
        return {"error": True, "detail": response.json().get("detail", "Error desconocido")}
    return response.json()


# --- Transacciones ---

def get_transactions(year: Optional[int] = None, month: Optional[int] = None,
                     category_id: Optional[str] = None,
                     start_date: Optional[str] = None, end_date: Optional[str] = None):
    """Obtiene transacciones con filtros opcionales."""
    params = {}
    if year:
        params["year"] = year
    if month:
        params["month"] = month
    if category_id:
        params["category_id"] = category_id
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    response = requests.get(f"{BASE_URL}/transactions/", params=params)
    return _handle_response(response)


def create_transaction(description: str, amount: float, type: str, category_id: str, date: str):
    """Crea una transacción."""
    payload = {
        "description": description,
        "amount": amount,
        "type": type,
        "category_id": category_id,
        "date": date,
    }
    response = requests.post(f"{BASE_URL}/transactions/", json=payload)
    return _handle_response(response)


def delete_transaction(transaction_id: str):
    """Elimina una transacción."""
    response = requests.delete(f"{BASE_URL}/transactions/{transaction_id}")
    return _handle_response(response)


def get_balance():
    """Obtiene el balance total."""
    response = requests.get(f"{BASE_URL}/transactions/balance")
    return _handle_response(response)


def get_monthly_summary(year: int, month: int):
    """Obtiene resumen mensual."""
    response = requests.get(f"{BASE_URL}/transactions/summary/{year}/{month}")
    return _handle_response(response)


# --- Categorías ---

def get_categories():
    """Obtiene todas las categorías."""
    response = requests.get(f"{BASE_URL}/categories/")
    return _handle_response(response)


def create_category(name: str, emoji: str = "📁", color: str = "#6366f1"):
    """Crea una categoría."""
    payload = {"name": name, "emoji": emoji, "color": color}
    response = requests.post(f"{BASE_URL}/categories/", json=payload)
    return _handle_response(response)


# --- Presupuestos ---

def get_budgets():
    """Obtiene todos los presupuestos."""
    response = requests.get(f"{BASE_URL}/budgets/")
    return _handle_response(response)


def create_budget(category_id: str, monthly_limit: float, month: str):
    """Crea un presupuesto."""
    payload = {"category_id": category_id, "monthly_limit": monthly_limit, "month": month}
    response = requests.post(f"{BASE_URL}/budgets/", json=payload)
    return _handle_response(response)


def delete_budget(budget_id: str):
    """Elimina un presupuesto."""
    response = requests.delete(f"{BASE_URL}/budgets/{budget_id}")
    return _handle_response(response)


def get_budget_status(month: str):
    """Estado de presupuestos para un mes."""
    response = requests.get(f"{BASE_URL}/budgets/status/{month}")
    return _handle_response(response)


# --- Metas ---

def get_goals():
    """Obtiene todas las metas."""
    response = requests.get(f"{BASE_URL}/goals/")
    return _handle_response(response)


def create_goal(name: str, target_amount: float, deadline: str, current_amount: float = 0):
    """Crea una meta."""
    payload = {
        "name": name,
        "target_amount": target_amount,
        "deadline": deadline,
        "current_amount": current_amount,
    }
    response = requests.post(f"{BASE_URL}/goals/", json=payload)
    return _handle_response(response)


def delete_goal(goal_id: str):
    """Elimina una meta."""
    response = requests.delete(f"{BASE_URL}/goals/{goal_id}")
    return _handle_response(response)


def add_goal_contribution(goal_id: str, amount: float, contribution_date: str):
    """Agrega contribución a una meta."""
    payload = {"goal_id": goal_id, "amount": amount, "date": contribution_date}
    response = requests.post(f"{BASE_URL}/goals/{goal_id}/contribute", json=payload)
    return _handle_response(response)


def get_goal_progress(goal_id: str):
    """Obtiene el progreso de una meta."""
    response = requests.get(f"{BASE_URL}/goals/{goal_id}/progress")
    return _handle_response(response)


# --- Calculadora ---

def calculate_compound_interest(principal: float, annual_rate: float, years: int, compounds_per_year: int = 12):
    """Calcula interés compuesto."""
    payload = {
        "principal": principal,
        "annual_rate": annual_rate,
        "years": years,
        "compounds_per_year": compounds_per_year,
    }
    response = requests.post(f"{BASE_URL}/calculator/compound-interest", json=payload)
    return _handle_response(response)


def calculate_savings_projection(monthly_saving: float, months: int, annual_rate: float = 0):
    """Proyección de ahorro."""
    payload = {"monthly_saving": monthly_saving, "months": months, "annual_rate": annual_rate}
    response = requests.post(f"{BASE_URL}/calculator/savings-projection", json=payload)
    return _handle_response(response)


def calculate_time_to_goal(target_amount: float, monthly_saving: float, annual_rate: float = 0):
    """Tiempo para alcanzar meta."""
    payload = {"target_amount": target_amount, "monthly_saving": monthly_saving, "annual_rate": annual_rate}
    response = requests.post(f"{BASE_URL}/calculator/time-to-goal", json=payload)
    return _handle_response(response)


def simulate_debt(debt_amount: float, annual_rate: float, monthly_payment: float):
    """Simulación de deuda."""
    payload = {"debt_amount": debt_amount, "annual_rate": annual_rate, "monthly_payment": monthly_payment}
    response = requests.post(f"{BASE_URL}/calculator/debt-simulation", json=payload)
    return _handle_response(response)
