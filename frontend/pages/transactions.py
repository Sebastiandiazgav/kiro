import streamlit as st
from datetime import date, datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils.api_client import (
    get_transactions, create_transaction, delete_transaction, get_categories
)


def render():
    """Renderiza la página de gestión de transacciones."""
    st.header("💳 Transacciones")

    # Obtener categorías
    categories = get_categories()
    if not isinstance(categories, list):
        st.error("No se pudieron cargar las categorías.")
        return

    cat_map = {c["id"]: c for c in categories}
    cat_options = {f"{c['emoji']} {c['name']}": c["id"] for c in categories}

    # --- Formulario para nueva transacción ---
    st.subheader("➕ Nueva Transacción")

    with st.form("new_transaction", clear_on_submit=True):
        col1, col2 = st.columns(2)

        with col1:
            description = st.text_input("Descripción", placeholder="Ej: Almuerzo, Salario mensual...")
            amount = st.number_input("Monto ($)", min_value=0.01, step=0.01, value=0.01)
            tx_type = st.selectbox("Tipo", ["gasto", "ingreso"])

        with col2:
            category_label = st.selectbox("Categoría", list(cat_options.keys()))
            tx_date = st.date_input("Fecha", value=date.today())

        submitted = st.form_submit_button("💾 Guardar Transacción", use_container_width=True)

        if submitted:
            if not description.strip():
                st.error("La descripción es obligatoria.")
            else:
                result = create_transaction(
                    description=description,
                    amount=amount,
                    type=tx_type,
                    category_id=cat_options[category_label],
                    date=tx_date.isoformat()
                )
                if isinstance(result, dict) and "error" not in result:
                    st.success("✅ Transacción registrada correctamente.")
                    st.rerun()
                else:
                    st.error(f"Error: {result.get('detail', 'No se pudo guardar')}")

    st.divider()

    # --- Filtros ---
    st.subheader("📋 Historial de Transacciones")

    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        filter_type = st.selectbox("Filtrar por tipo", ["Todos", "Ingresos", "Gastos"])
    with col_f2:
        filter_month = st.selectbox("Mes", ["Todos"] + [
            f"{datetime.now().year}-{m:02d}" for m in range(1, 13)
        ])
    with col_f3:
        filter_category = st.selectbox("Categoría", ["Todas"] + list(cat_options.keys()))

    # Obtener transacciones
    params = {}
    if filter_month != "Todos":
        parts = filter_month.split("-")
        params["year"] = int(parts[0])
        params["month"] = int(parts[1])

    transactions = get_transactions(**params)

    if not isinstance(transactions, list) or not transactions:
        st.info("No hay transacciones que mostrar.")
        return

    # Aplicar filtros locales
    if filter_type == "Ingresos":
        transactions = [t for t in transactions if t["type"] == "ingreso"]
    elif filter_type == "Gastos":
        transactions = [t for t in transactions if t["type"] == "gasto"]

    if filter_category != "Todas":
        cat_id = cat_options[filter_category]
        transactions = [t for t in transactions if t["category_id"] == cat_id]

    # Ordenar por fecha descendente
    transactions.sort(key=lambda t: t["date"], reverse=True)

    # --- Mostrar transacciones ---
    for tx in transactions:
        cat = cat_map.get(tx["category_id"], {"emoji": "📁", "name": "Otros"})
        icon = "🟢" if tx["type"] == "ingreso" else "🔴"
        sign = "+" if tx["type"] == "ingreso" else "-"

        col1, col2, col3, col4 = st.columns([1, 3, 2, 1])
        with col1:
            st.write(f"{icon} {cat['emoji']}")
        with col2:
            st.write(f"**{tx['description']}**")
            st.caption(f"{cat['name']} · {tx['date']}")
        with col3:
            color = "green" if tx["type"] == "ingreso" else "red"
            st.markdown(f"<span style='color:{color}; font-size:1.2em'>{sign}${tx['amount']:,.2f}</span>",
                       unsafe_allow_html=True)
        with col4:
            if st.button("🗑️", key=f"del_{tx['id']}", help="Eliminar"):
                delete_transaction(tx["id"])
                st.rerun()
