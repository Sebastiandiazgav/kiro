import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils.api_client import get_transactions, get_balance, get_categories, get_budget_status


def render():
    """Renderiza el dashboard principal."""
    st.header("📊 Dashboard")

    # Balance general
    balance_data = get_balance()
    if isinstance(balance_data, dict) and "error" not in balance_data:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("💰 Ingresos Totales", f"${balance_data['total_income']:,.2f}")
        with col2:
            st.metric("💸 Gastos Totales", f"${balance_data['total_expenses']:,.2f}")
        with col3:
            balance = balance_data['balance']
            st.metric("📈 Balance", f"${balance:,.2f}",
                     delta=f"${balance:,.2f}",
                     delta_color="normal" if balance >= 0 else "inverse")

    st.divider()

    # Obtener datos
    transactions = get_transactions()
    categories = get_categories()

    if not transactions or isinstance(transactions, dict):
        st.info("No hay transacciones registradas aún. ¡Comienza agregando una!")
        return

    # Crear mapa de categorías
    cat_map = {c["id"]: c for c in categories} if isinstance(categories, list) else {}

    # --- Gráfico de distribución de gastos por categoría ---
    st.subheader("🥧 Distribución de Gastos por Categoría")
    expenses = [t for t in transactions if t["type"] == "gasto"]

    if expenses:
        cat_totals = {}
        for t in expenses:
            cat_name = cat_map.get(t["category_id"], {}).get("name", "Otros")
            cat_color = cat_map.get(t["category_id"], {}).get("color", "#6b7280")
            if cat_name not in cat_totals:
                cat_totals[cat_name] = {"total": 0, "color": cat_color}
            cat_totals[cat_name]["total"] += t["amount"]

        fig_pie = px.pie(
            values=[v["total"] for v in cat_totals.values()],
            names=list(cat_totals.keys()),
            color_discrete_sequence=[v["color"] for v in cat_totals.values()],
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)
    else:
        st.info("No hay gastos registrados.")

    # --- Ingresos vs Gastos por mes ---
    st.subheader("📊 Ingresos vs Gastos por Mes")
    monthly_data = {}
    for t in transactions:
        month_key = t["date"][:7]  # YYYY-MM
        if month_key not in monthly_data:
            monthly_data[month_key] = {"ingresos": 0, "gastos": 0}
        if t["type"] == "ingreso":
            monthly_data[month_key]["ingresos"] += t["amount"]
        else:
            monthly_data[month_key]["gastos"] += t["amount"]

    if monthly_data:
        months_sorted = sorted(monthly_data.keys())
        fig_bar = go.Figure(data=[
            go.Bar(name="Ingresos", x=months_sorted,
                   y=[monthly_data[m]["ingresos"] for m in months_sorted],
                   marker_color="#10b981"),
            go.Bar(name="Gastos", x=months_sorted,
                   y=[monthly_data[m]["gastos"] for m in months_sorted],
                   marker_color="#ef4444"),
        ])
        fig_bar.update_layout(barmode='group', xaxis_title="Mes", yaxis_title="Monto ($)")
        st.plotly_chart(fig_bar, use_container_width=True)

    # --- Evolución del balance ---
    st.subheader("📈 Evolución del Balance")
    if monthly_data:
        balance_evolution = []
        cumulative = 0
        for month in months_sorted:
            cumulative += monthly_data[month]["ingresos"] - monthly_data[month]["gastos"]
            balance_evolution.append(cumulative)

        fig_line = px.line(x=months_sorted, y=balance_evolution,
                          labels={"x": "Mes", "y": "Balance Acumulado ($)"},
                          markers=True)
        fig_line.update_traces(line_color="#6366f1")
        st.plotly_chart(fig_line, use_container_width=True)

    # --- Estado de presupuestos del mes actual ---
    st.subheader("🎯 Estado de Presupuestos (Mes Actual)")
    current_month = datetime.now().strftime("%Y-%m")
    budget_status = get_budget_status(current_month)

    if isinstance(budget_status, list) and budget_status:
        for bs in budget_status:
            cat_name = cat_map.get(bs["category_id"], {}).get("name", "Categoría")
            cat_emoji = cat_map.get(bs["category_id"], {}).get("emoji", "📁")
            color = "🟢" if bs["alert"] == "verde" else "🟡" if bs["alert"] == "amarillo" else "🔴"

            col1, col2 = st.columns([3, 1])
            with col1:
                st.progress(min(bs["percentage"] / 100, 1.0),
                           text=f"{color} {cat_emoji} {cat_name}: ${bs['spent']:,.2f} / ${bs['monthly_limit']:,.2f} ({bs['percentage']}%)")
            with col2:
                st.write(f"Restante: ${bs['remaining']:,.2f}")
    else:
        st.info("No hay presupuestos configurados para este mes.")
