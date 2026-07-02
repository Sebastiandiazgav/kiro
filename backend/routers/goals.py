from fastapi import APIRouter, HTTPException
from backend.models.schemas import GoalCreate, GoalContribution
from backend.services import goal_service

router = APIRouter(prefix="/goals", tags=["Metas de Ahorro"])


@router.get("/")
def list_goals():
    """Lista todas las metas de ahorro."""
    return goal_service.get_all_goals()


@router.get("/{goal_id}")
def get_goal(goal_id: str):
    """Obtiene una meta específica."""
    goal = goal_service.get_goal(goal_id)
    if not goal:
        raise HTTPException(status_code=404, detail="Meta no encontrada")
    return goal


@router.post("/", status_code=201)
def create_goal(data: GoalCreate):
    """Crea una nueva meta de ahorro."""
    return goal_service.create_goal(data)


@router.put("/{goal_id}")
def update_goal(goal_id: str, data: GoalCreate):
    """Actualiza una meta existente."""
    result = goal_service.update_goal(goal_id, data)
    if not result:
        raise HTTPException(status_code=404, detail="Meta no encontrada")
    return result


@router.delete("/{goal_id}")
def delete_goal(goal_id: str):
    """Elimina una meta."""
    success = goal_service.delete_goal(goal_id)
    if not success:
        raise HTTPException(status_code=404, detail="Meta no encontrada")
    return {"message": "Meta eliminada"}


@router.post("/{goal_id}/contribute")
def add_contribution(goal_id: str, contribution: GoalContribution):
    """Agrega una contribución a una meta de ahorro."""
    contribution.goal_id = goal_id
    result = goal_service.add_contribution(contribution)
    if not result:
        raise HTTPException(status_code=404, detail="Meta no encontrada")
    return result


@router.get("/{goal_id}/progress")
def get_progress(goal_id: str):
    """Obtiene el progreso detallado de una meta."""
    result = goal_service.get_goal_progress(goal_id)
    if not result:
        raise HTTPException(status_code=404, detail="Meta no encontrada")
    return result
