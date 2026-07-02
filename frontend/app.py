import streamlit as st
import sys
import os

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from frontend.pages import dashboard, transactions, budgets, goals, calculator, export

# Configuración de la página
st.set_page_config(
    page_title="Gestor Financiero Personal",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Sidebar con navegación
st.sidebar.title("💰 Gestor Financiero")
st.sidebar.markdown("---")

# Menú de navegación
page = st.sidebar.radio(
    "Navegación",
    [
        "📊 Dashboard",
        "💳 Transacciones",
        "🎯 Presupuestos",
        "🏆 Metas de Ahorro",
        "🧮 Calculadora",
        "📥 Exportar CSV",
    ],
)

st.sidebar.markdown("---")
st.sidebar.caption("Gestor Financiero Personal v1.0")
st.sidebar.caption("Workshop Kiro IDE")

# Renderizar la página seleccionada
if page == "📊 Dashboard":
    dashboard.render()
elif page == "💳 Transacciones":
    transactions.render()
elif page == "🎯 Presupuestos":
    budgets.render()
elif page == "🏆 Metas de Ahorro":
    goals.render()
elif page == "🧮 Calculadora":
    calculator.render()
elif page == "📥 Exportar CSV":
    export.render()
