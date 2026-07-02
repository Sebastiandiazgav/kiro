import math


def calculate_compound_interest(
    principal: float,
    annual_rate: float,
    years: int,
    compounds_per_year: int = 12
) -> dict:
    """
    Calcula el interés compuesto.
    Fórmula: A = P(1 + r/n)^(nt)
    """
    rate = annual_rate / 100
    amount = principal * (1 + rate / compounds_per_year) ** (compounds_per_year * years)
    interest_earned = amount - principal

    # Tabla año por año
    yearly_breakdown = []
    for year in range(1, years + 1):
        year_amount = principal * (1 + rate / compounds_per_year) ** (compounds_per_year * year)
        yearly_breakdown.append({
            "year": year,
            "amount": round(year_amount, 2),
            "interest_accumulated": round(year_amount - principal, 2)
        })

    return {
        "principal": principal,
        "annual_rate": annual_rate,
        "years": years,
        "compounds_per_year": compounds_per_year,
        "final_amount": round(amount, 2),
        "interest_earned": round(interest_earned, 2),
        "yearly_breakdown": yearly_breakdown
    }


def calculate_savings_projection(
    monthly_saving: float,
    months: int,
    annual_rate: float = 0
) -> dict:
    """
    Proyección de ahorro: cuánto tendré si ahorro X al mes durante Y meses.
    Con tasa opcional de rendimiento.
    """
    monthly_rate = (annual_rate / 100) / 12
    total_saved = 0
    monthly_breakdown = []

    for month in range(1, months + 1):
        total_saved = (total_saved + monthly_saving) * (1 + monthly_rate)
        if month % 3 == 0 or month == months:  # Cada 3 meses + último
            monthly_breakdown.append({
                "month": month,
                "accumulated": round(total_saved, 2)
            })

    total_contributed = monthly_saving * months
    interest_earned = total_saved - total_contributed

    return {
        "monthly_saving": monthly_saving,
        "months": months,
        "annual_rate": annual_rate,
        "total_accumulated": round(total_saved, 2),
        "total_contributed": round(total_contributed, 2),
        "interest_earned": round(interest_earned, 2),
        "breakdown": monthly_breakdown
    }


def calculate_time_to_goal(
    target_amount: float,
    monthly_saving: float,
    annual_rate: float = 0
) -> dict:
    """
    Calcula cuántos meses se necesitan para alcanzar una meta.
    """
    monthly_rate = (annual_rate / 100) / 12
    accumulated = 0
    months = 0
    max_months = 1200  # Máximo 100 años

    while accumulated < target_amount and months < max_months:
        accumulated = (accumulated + monthly_saving) * (1 + monthly_rate)
        months += 1

    years = months // 12
    remaining_months = months % 12

    return {
        "target_amount": target_amount,
        "monthly_saving": monthly_saving,
        "annual_rate": annual_rate,
        "months_needed": months,
        "years": years,
        "remaining_months": remaining_months,
        "description": f"{years} años y {remaining_months} meses",
        "final_amount": round(accumulated, 2)
    }


def simulate_debt(
    debt_amount: float,
    annual_rate: float,
    monthly_payment: float
) -> dict:
    """
    Simula el pago de una deuda.
    Retorna cuánto tiempo toma saldarla y el total pagado.
    """
    monthly_rate = (annual_rate / 100) / 12

    # Verificar que el pago mensual cubra al menos el interés
    min_payment = debt_amount * monthly_rate
    if monthly_payment <= min_payment:
        return {
            "error": True,
            "message": f"El pago mensual (${monthly_payment:.2f}) no cubre el interés mensual (${min_payment:.2f}). La deuda nunca se pagará.",
            "minimum_payment_needed": round(min_payment + 0.01, 2)
        }

    balance = debt_amount
    months = 0
    total_paid = 0
    total_interest = 0
    payment_schedule = []

    while balance > 0 and months < 1200:
        interest = balance * monthly_rate
        principal_paid = min(monthly_payment - interest, balance)
        balance -= principal_paid
        total_paid += monthly_payment if balance > 0 else (principal_paid + interest)
        total_interest += interest
        months += 1

        if months <= 12 or months % 12 == 0 or balance <= 0:
            payment_schedule.append({
                "month": months,
                "payment": round(monthly_payment if balance > 0 else (principal_paid + interest), 2),
                "principal": round(principal_paid, 2),
                "interest": round(interest, 2),
                "remaining_balance": round(max(balance, 0), 2)
            })

    years = months // 12
    remaining_months = months % 12

    return {
        "error": False,
        "debt_amount": debt_amount,
        "annual_rate": annual_rate,
        "monthly_payment": monthly_payment,
        "months_to_pay": months,
        "years": years,
        "remaining_months": remaining_months,
        "description": f"{years} años y {remaining_months} meses",
        "total_paid": round(total_paid, 2),
        "total_interest": round(total_interest, 2),
        "payment_schedule": payment_schedule
    }
