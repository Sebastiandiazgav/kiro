from pydantic import BaseModel, Field
from typing import Optional
from datetime import date
from enum import Enum
import uuid


class TransactionType(str, Enum):
    income = "ingreso"
    expense = "gasto"


class TransactionCreate(BaseModel):
    description: str = Field(..., min_length=1, max_length=200)
    amount: float = Field(..., gt=0)
    type: TransactionType
    category_id: str
    date: date


class Transaction(TransactionCreate):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))


class CategoryCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    emoji: str = Field(default="📁")
    color: str = Field(default="#6366f1")


class Category(CategoryCreate):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))


class BudgetCreate(BaseModel):
    category_id: str
    monthly_limit: float = Field(..., gt=0)
    month: str = Field(..., pattern=r"^\d{4}-\d{2}$")  # formato YYYY-MM


class Budget(BudgetCreate):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))


class GoalCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    target_amount: float = Field(..., gt=0)
    deadline: date
    current_amount: float = Field(default=0, ge=0)


class Goal(GoalCreate):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))


class GoalContribution(BaseModel):
    goal_id: str
    amount: float = Field(..., gt=0)
    date: date


# Calculadora Financiera
class CompoundInterestRequest(BaseModel):
    principal: float = Field(..., gt=0, description="Capital inicial")
    annual_rate: float = Field(..., gt=0, description="Tasa anual en porcentaje")
    years: int = Field(..., gt=0, description="Número de años")
    compounds_per_year: int = Field(default=12, gt=0, description="Capitalizaciones por año")


class SavingsProjectionRequest(BaseModel):
    monthly_saving: float = Field(..., gt=0, description="Ahorro mensual")
    months: int = Field(..., gt=0, description="Número de meses")
    annual_rate: float = Field(default=0, ge=0, description="Tasa anual en porcentaje")


class TimeToGoalRequest(BaseModel):
    target_amount: float = Field(..., gt=0, description="Monto objetivo")
    monthly_saving: float = Field(..., gt=0, description="Ahorro mensual")
    annual_rate: float = Field(default=0, ge=0, description="Tasa anual en porcentaje")


class DebtSimulationRequest(BaseModel):
    debt_amount: float = Field(..., gt=0, description="Monto de la deuda")
    annual_rate: float = Field(..., gt=0, description="Tasa anual en porcentaje")
    monthly_payment: float = Field(..., gt=0, description="Pago mensual")
