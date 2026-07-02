import streamlit as st
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils.api_client import (
    get_categories, get_budgets, create_budget, delete_budget, get_budget_status
)


def render():
    """Renderiza la página de presupuestos."""
    st.header("🎯 Presupuestos")

    categories = get_categories()
    if not isinstance(categories, list):
        st.error("No se pudieron cargar las categorías.")
        return

    cat_map = {c["id"]: c for c in categories}
    cat_options = {f"{c['emoji']} {c['name']}": c["id"] for c in categories}

    # --- Crear presupuesto ---
    st.subheader("➕ Nuevo Presupuesto")

    with st.form("new_budget", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            category_label = st.selectbox("Categoría", list(cat_options.keys()))
        with col2:
            monthly_limit = st.number_input("Límite Mensual ($)", min_value=1.0, step=10.0, value=100.0)
        with col3:
            month = st.text_input("Mes (YYYY-MM)", value=datetime.now().strftime("%Y-%m"))

        submitted = st.form_submit_button("💾 Crear Presupuesto", use_container_width=True)

        if submitted:
            result = create_budget(
                category_id=cat_options[category_label],
                monthly_limit=monthly_limit,
                month=month
            )
            if isinstance(result, dict) and "error" not in result:
                st.success("✅ Presupuesto creado correctamente.")
                st.rerun()
            else:
                st.error(f"Error: {result.get('detail', 'No se pudo crear')}")

    st.divider()

    # --- Estado de presupuestos ---
    st.subheader("📊 Estado de Presupuestos")

    selected_month = st.text_input("Ver mes:", value=datetime.now().strftime("%Y-%m"), key="view_month")

    budget_status = get_budget_status(selected_month)

    if isinstance(budget_status, list) and budget_status:
        for bs in budget_status:
            cat = cat_map.get(bs["category_id"], {"emoji": "📁", "name": "Categoría", "color": "#6b7280"})

            # Alertas visuales
            if bs["alert"] == "rojo":
                alert_icon = "🔴"
                alert_msg = "⚠️ ¡Presupuesto excedido!"
            elif bs["alert"] == "amarillo":
                alert_icon = "🟡"
                alert_msg = "⚡ Cerca del límite"
            else:
                alert_icon = "🟢"
                alert_msg = "✅ En buen estado"

            with st.container():
                col1, col2, col3 = st.columns([2, 2, 1])
                with col1:
                    st.write(f"{alert_icon} {cat['emoji']} **{cat['name']}**")
                    st.progress(min(bs["percentage"] / 100, 1.0))
                with col2:
                    st.write(f"Gastado: **${bs['spent']:,.2f}** / ${bs['monthly_limit']:,.2f}")
                    st.caption(f"{alert_msg} · {bs['percentage']}% utilizado")
                with col3:
                    remaining = bs['remaining']
                    color = "green" if remaining > 0 else "red"
                    st.markdown(f"<span style='color:{color}'>Restante: ${remaining:,.2f}</span>",
                               unsafe_allow_html=True)
                st.divider()
    else:
        st.info("No hay presupuestos para este mes. ¡Crea uno arriba!")

    # --- Lista de presupuestos existentes ---
    st.subheader("📋 Presupuestos Registrados")
    budgets = get_budgets()

    if isinstance(budgets, list) and budgets:
        for b in budgets:
            cat = cat_map.get(b["category_id"], {"emoji": "📁", "name": "Categoría"})
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.write(f"{cat['emoji']} {cat['name']} - **{b['month']}**")
            with col2:
                st.write(f"Límite: ${b['monthly_limit']:,.2f}")
            with col3:
                if st.button("🗑️", key=f"del_budget_{b['id']}"):
                    delete_budget(b["id"])
                    st.rerun()
    else:
        st.info("No hay presupuestos creados.")
