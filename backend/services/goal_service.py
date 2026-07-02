from backend.storage.json_storage import (
    read_json, append_to_json, update_in_json, delete_from_json, find_by_id
)
from backend.models.schemas import Goal, GoalCreate, GoalContribution
from datetime import date, timedelta
import uuid
import math

FILENAME = "goals.json"


def get_all_goals() -> list[dict]:
    """Obtiene todas las metas de ahorro."""
    return read_json(FILENAME)


def get_goal(goal_id: str) -> dict | None:
    """Obtiene una meta por su ID."""
    return find_by_id(FILENAME, goal_id)


def create_goal(data: GoalCreate) -> dict:
    """Crea una nueva meta de ahorro."""
    goal = Goal(
        id=str(uuid.uuid4()),
        **data.model_dump()
    )
    goal_dict = goal.model_dump()
    goal_dict["deadline"] = goal_dict["deadline"].isoformat()
    append_to_json(FILENAME, goal_dict)
    return goal_dict


def update_goal(goal_id: str, data: GoalCreate) -> dict | None:
    """Actualiza una meta existente."""
    existing = find_by_id(FILENAME, goal_id)
    if not existing:
        return None
    updated = data.model_dump()
    updated["deadline"] = updated["deadline"].isoformat()
    updated["id"] = goal_id
    update_in_json(FILENAME, goal_id, updated)
    return {**existing, **updated}


def delete_goal(goal_id: str) -> bool:
    """Elimina una meta."""
    return delete_from_json(FILENAME, goal_id)


def add_contribution(contribution: GoalContribution) -> dict | None:
    """Agrega una contribución a una meta de ahorro."""
    goal = find_by_id(FILENAME, contribution.goal_id)
    if not goal:
        return None

    new_amount = goal["current_amount"] + contribution.amount
    update_in_json(FILENAME, contribution.goal_id, {"current_amount": new_amount})

    return {
        "goal_id": contribution.goal_id,
        "contributed": contribution.amount,
        "new_total": new_amount,
        "target": goal["target_amount"],
        "progress_percentage": round((new_amount / goal["target_amount"]) * 100, 1)
    }


def get_goal_progress(goal_id: str) -> dict | None:
    """Calcula el progreso de una meta."""
    goal = find_by_id(FILENAME, goal_id)
    if not goal:
        return None

    progress_pct = (goal["current_amount"] / goal["target_amount"]) * 100
    remaining = goal["target_amount"] - goal["current_amount"]

    # Calcular cuánto falta por mes
    today = date.today()
    deadline = date.fromisoformat(goal["deadline"])
    days_remaining = (deadline - today).days
    months_remaining = max(days_remaining / 30, 1)
    monthly_needed = remaining / months_remaining if remaining > 0 else 0

    return {
        "goal_id": goal_id,
        "name": goal["name"],
        "target_amount": goal["target_amount"],
        "current_amount": goal["current_amount"],
        "remaining": remaining,
        "progress_percentage": round(progress_pct, 1),
        "days_remaining": max(days_remaining, 0),
        "monthly_needed": round(monthly_needed, 2),
        "is_completed": goal["current_amount"] >= goal["target_amount"],
        "is_overdue": days_remaining < 0 and goal["current_amount"] < goal["target_amount"]
    }
