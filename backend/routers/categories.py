from fastapi import APIRouter, HTTPException
from backend.models.schemas import CategoryCreate, Category
from backend.storage.json_storage import (
    read_json, append_to_json, update_in_json, delete_from_json, find_by_id, write_json
)
import uuid

router = APIRouter(prefix="/categories", tags=["Categorías"])

FILENAME = "categories.json"

# Categorías predefinidas
DEFAULT_CATEGORIES = [
    {"id": "cat-alimentacion", "name": "Alimentación", "emoji": "🍽️", "color": "#ef4444"},
    {"id": "cat-transporte", "name": "Transporte", "emoji": "🚗", "color": "#f97316"},
    {"id": "cat-entretenimiento", "name": "Entretenimiento", "emoji": "🎬", "color": "#a855f7"},
    {"id": "cat-salud", "name": "Salud", "emoji": "🏥", "color": "#22c55e"},
    {"id": "cat-educacion", "name": "Educación", "emoji": "📚", "color": "#3b82f6"},
    {"id": "cat-hogar", "name": "Hogar", "emoji": "🏠", "color": "#eab308"},
    {"id": "cat-ropa", "name": "Ropa", "emoji": "👕", "color": "#ec4899"},
    {"id": "cat-servicios", "name": "Servicios", "emoji": "💡", "color": "#14b8a6"},
    {"id": "cat-salario", "name": "Salario", "emoji": "💰", "color": "#10b981"},
    {"id": "cat-freelance", "name": "Freelance", "emoji": "💻", "color": "#6366f1"},
    {"id": "cat-otros", "name": "Otros", "emoji": "📁", "color": "#6b7280"},
]


def _ensure_defaults():
    """Asegura que existan las categorías predefinidas."""
    existing = read_json(FILENAME)
    if not existing:
        write_json(FILENAME, DEFAULT_CATEGORIES)
        return DEFAULT_CATEGORIES
    return existing


@router.get("/")
def list_categories():
    """Lista todas las categorías."""
    return _ensure_defaults()


@router.post("/", status_code=201)
def create_category(data: CategoryCreate):
    """Crea una nueva categoría personalizada."""
    _ensure_defaults()
    category = Category(
        id=str(uuid.uuid4()),
        **data.model_dump()
    )
    cat_dict = category.model_dump()
    append_to_json(FILENAME, cat_dict)
    return cat_dict


@router.put("/{category_id}")
def update_category(category_id: str, data: CategoryCreate):
    """Actualiza una categoría."""
    existing = find_by_id(FILENAME, category_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    updated = data.model_dump()
    updated["id"] = category_id
    update_in_json(FILENAME, category_id, updated)
    return {**existing, **updated}


@router.delete("/{category_id}")
def delete_category(category_id: str):
    """Elimina una categoría."""
    success = delete_from_json(FILENAME, category_id)
    if not success:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return {"message": "Categoría eliminada"}
