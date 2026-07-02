"""
Script para iniciar el servidor backend (FastAPI + Uvicorn).
Ejecutar: python run_backend.py
"""
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
