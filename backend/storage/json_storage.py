import json
import os
from typing import Any

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def _ensure_data_dir():
    """Crea el directorio data si no existe."""
    os.makedirs(DATA_DIR, exist_ok=True)


def _get_file_path(filename: str) -> str:
    """Retorna la ruta completa del archivo JSON."""
    return os.path.join(DATA_DIR, filename)


def read_json(filename: str) -> list[dict]:
    """Lee datos de un archivo JSON. Retorna lista vacía si no existe."""
    _ensure_data_dir()
    filepath = _get_file_path(filename)
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filename: str, data: list[dict]) -> None:
    """Escribe datos en un archivo JSON."""
    _ensure_data_dir()
    filepath = _get_file_path(filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, default=str)


def append_to_json(filename: str, item: dict) -> None:
    """Agrega un elemento a un archivo JSON."""
    data = read_json(filename)
    data.append(item)
    write_json(filename, data)


def update_in_json(filename: str, item_id: str, updated_data: dict) -> bool:
    """Actualiza un elemento por su ID. Retorna True si se encontró y actualizó."""
    data = read_json(filename)
    for i, item in enumerate(data):
        if item["id"] == item_id:
            data[i] = {**item, **updated_data}
            write_json(filename, data)
            return True
    return False


def delete_from_json(filename: str, item_id: str) -> bool:
    """Elimina un elemento por su ID. Retorna True si se encontró y eliminó."""
    data = read_json(filename)
    original_length = len(data)
    data = [item for item in data if item["id"] != item_id]
    if len(data) < original_length:
        write_json(filename, data)
        return True
    return False


def find_by_id(filename: str, item_id: str) -> dict | None:
    """Busca un elemento por su ID."""
    data = read_json(filename)
    for item in data:
        if item["id"] == item_id:
            return item
    return None
