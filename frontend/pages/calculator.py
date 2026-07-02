import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils.api_client import (
    calculate_compound_interest, calculate_savings_projection,
    calculate_time_to_goal, simulate_debt
)


def render():
    """Renderiza la página de calculadora financiera."""
    st.header("🧮 Calculadora Financiera")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Interés Compuesto",
        "💰 Proyección de Ahorro",
        "🎯 Tiempo para Meta",
        "💳 Simulador de Deuda"
    ])

    # --- Interés Compuesto ---
    with tab1:
        st.subheader("Calculadora de Interés Compuesto")
        st.caption("Calcula cuánto crecerá tu inversión con el tiempo.")

        col1, col2 = st.columns(2)
        with col1:
            principal = st.number_input("Capital Inicial ($)", min_value=1.0, step=100.0, value=10000.0, key="ci_principal")
            annual_rate = st.number_input("Tasa Anual (%)", min_value=0.01, step=0.5, value=8.0, key="ci_rate")
        with col2:
            years = st.number_input("Años", min_value=1, step=1, value=10, key="ci_years")
            compounds = st.selectbox("Capitalización", [
                ("Mensual", 12), ("Trimestral", 4), ("Semestral", 2), ("Anual", 1)
            ], format_func=lambda x: x[0], key="ci_comp")

        if st.button("📊 Calcular", key="ci_btn", use_container_width=True):
            result = calculate_compound_interest(principal, annual_rate, years, compounds[1])

            if isinstance(result, dict) and "error" not in result:
                col_r1, col_r2, col_r3 = st.columns(3)
                with col_r1:
                    st.metric("Monto Final", f"${result['final_amount']:,.2f}")
                with col_r2:
                    st.metric("Interés Ganado", f"${result['interest_earned']:,.2f}")
                with col_r3:
                    growth = (result['interest_earned'] / principal) * 100
                    st.metric("Crecimiento", f"{growth:.1f}%")

                # Gráfico de crecimiento
                breakdown = result["yearly_breakdown"]
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=[b["year"] for b in breakdown],
                    y=[b["amount"] for b in breakdown],
                    mode='lines+markers',
                    name='Monto Total',
                    line=dict(color='#6366f1')
                ))
                fig.add_hline(y=principal, line_dash="dash", line_color="gray",
                             annotation_text="Capital Inicial")
                fig.update_layout(xaxis_title="Año", yaxis_title="Monto ($)")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.error("Error en el cálculo.")

    # --- Proyección de Ahorro ---
    with tab2:
        st.subheader("Proyección de Ahorro Mensual")
        st.caption("¿Cuánto tendrás si ahorras una cantidad fija cada mes?")

        col1, col2 = st.columns(2)
        with col1:
            monthly_saving = st.number_input("Ahorro Mensual ($)", min_value=1.0, step=50.0, value=500.0, key="sp_monthly")
            months = st.number_input("Meses", min_value=1, step=6, value=24, key="sp_months")
        with col2:
            sp_rate = st.number_input("Tasa Anual de Rendimiento (%)", min_value=0.0, step=0.5, value=5.0, key="sp_rate")

        if st.button("📊 Proyectar", key="sp_btn", use_container_width=True):
            result = calculate_savings_projection(monthly_saving, months, sp_rate)

            if isinstance(result, dict) and "error" not in result:
                col_r1, col_r2, col_r3 = st.columns(3)
                with col_r1:
                    st.metric("Total Acumulado", f"${result['total_accumulated']:,.2f}")
                with col_r2:
                    st.metric("Total Aportado", f"${result['total_contributed']:,.2f}")
                with col_r3:
                    st.metric("Interés Ganado", f"${result['interest_earned']:,.2f}")

                # Gráfico
                breakdown = result["breakdown"]
                fig = px.area(x=[b["month"] for b in breakdown],
                             y=[b["accumulated"] for b in breakdown],
                             labels={"x": "Mes", "y": "Acumulado ($)"},
                             color_discrete_sequence=["#10b981"])
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.error("Error en el cálculo.")

    # --- Tiempo para Meta ---
    with tab3:
        st.subheader("¿Cuánto Tiempo para tu Meta?")
        st.caption("Calcula cuántos meses necesitas para alcanzar un objetivo.")

        col1, col2 = st.columns(2)
        with col1:
            target = st.number_input("Monto Objetivo ($)", min_value=1.0, step=500.0, value=50000.0, key="tg_target")
            tg_monthly = st.number_input("Ahorro Mensual ($)", min_value=1.0, step=50.0, value=1000.0, key="tg_monthly")
        with col2:
            tg_rate = st.number_input("Tasa Anual (%)", min_value=0.0, step=0.5, value=4.0, key="tg_rate")

        if st.button("📊 Calcular Tiempo", key="tg_btn", use_container_width=True):
            result = calculate_time_to_goal(target, tg_monthly, tg_rate)

            if isinstance(result, dict) and "error" not in result:
                st.success(f"🎯 Necesitas **{result['description']}** para alcanzar tu meta.")

                col_r1, col_r2 = st.columns(2)
                with col_r1:
                    st.metric("Meses Necesarios", result["months_needed"])
                with col_r2:
                    st.metric("Monto Final", f"${result['final_amount']:,.2f}")
            else:
                st.error("Error en el cálculo.")

    # --- Simulador de Deuda ---
    with tab4:
        st.subheader("Simulador de Pago de Deuda")
        st.caption("¿Cuánto tiempo te tomará pagar tu deuda?")

        col1, col2 = st.columns(2)
        with col1:
            debt = st.number_input("Monto de Deuda ($)", min_value=1.0, step=500.0, value=20000.0, key="ds_debt")
            ds_rate = st.number_input("Tasa Anual (%)", min_value=0.01, step=1.0, value=18.0, key="ds_rate")
        with col2:
            ds_payment = st.number_input("Pago Mensual ($)", min_value=1.0, step=50.0, value=800.0, key="ds_payment")

        if st.button("📊 Simular", key="ds_btn", use_container_width=True):
            result = simulate_debt(debt, ds_rate, ds_payment)

            if isinstance(result, dict):
                if result.get("error"):
                    st.error(f"⚠️ {result['message']}")
                    st.info(f"Pago mínimo necesario: ${result.get('minimum_payment_needed', 0):,.2f}")
                else:
                    st.success(f"💳 Pagarás la deuda en **{result['description']}**.")

                    col_r1, col_r2, col_r3 = st.columns(3)
                    with col_r1:
                        st.metric("Total a Pagar", f"${result['total_paid']:,.2f}")
                    with col_r2:
                        st.metric("Total Intereses", f"${result['total_interest']:,.2f}")
                    with col_r3:
                        st.metric("Meses", result["months_to_pay"])

                    # Gráfico de amortización
                    schedule = result["payment_schedule"]
                    fig = go.Figure()
                    fig.add_trace(go.Scatter(
                        x=[s["month"] for s in schedule],
                        y=[s["remaining_balance"] for s in schedule],
                        mode='lines+markers',
                        name='Saldo Restante',
                        line=dict(color='#ef4444')
                    ))
                    fig.update_layout(xaxis_title="Mes", yaxis_title="Saldo ($)")
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.error("Error en la simulación.")
