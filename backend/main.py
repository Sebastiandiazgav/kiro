from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routers import transactions, categories, budgets, goals, calculator

app = FastAPI(
    title="Gestor Financiero Personal",
    description="API para gestión de finanzas personales con calculadora financiera",
    version="1.0.0",
)

# Configurar CORS para que Streamlit pueda consumir la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(transactions.router, prefix="/api")
app.include_router(categories.router, prefix="/api")
app.include_router(budgets.router, prefix="/api")
app.include_router(goals.router, prefix="/api")
app.include_router(calculator.router, prefix="/api")


@app.get("/")
def root():
    return {
        "message": "Gestor Financiero Personal API",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}
