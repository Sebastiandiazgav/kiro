from fastapi import APIRouter
from backend.models.schemas import (
    CompoundInterestRequest,
    SavingsProjectionRequest,
    TimeToGoalRequest,
    DebtSimulationRequest,
)
from backend.services import calculator_service

router = APIRouter(prefix="/calculator", tags=["Calculadora Financiera"])


@router.post("/compound-interest")
def compound_interest(data: CompoundInterestRequest):
    """
    Calcula el interés compuesto.
    Retorna el monto final, interés ganado y desglose anual.
    """
    return calculator_service.calculate_compound_interest(
        principal=data.principal,
        annual_rate=data.annual_rate,
        years=data.years,
        compounds_per_year=data.compounds_per_year,
    )


@router.post("/savings-projection")
def savings_projection(data: SavingsProjectionRequest):
    """
    Proyección de ahorro mensual.
    Calcula cuánto se acumulará ahorrando X al mes durante Y meses.
    """
    return calculator_service.calculate_savings_projection(
        monthly_saving=data.monthly_saving,
        months=data.months,
        annual_rate=data.annual_rate,
    )


@router.post("/time-to-goal")
def time_to_goal(data: TimeToGoalRequest):
    """
    Calcula el tiempo necesario para alcanzar una meta de ahorro.
    """
    return calculator_service.calculate_time_to_goal(
        target_amount=data.target_amount,
        monthly_saving=data.monthly_saving,
        annual_rate=data.annual_rate,
    )


@router.post("/debt-simulation")
def debt_simulation(data: DebtSimulationRequest):
    """
    Simula el pago de una deuda.
    Calcula tiempo para saldarla y total de intereses pagados.
    """
    return calculator_service.simulate_debt(
        debt_amount=data.debt_amount,
        annual_rate=data.annual_rate,
        monthly_payment=data.monthly_payment,
    )
