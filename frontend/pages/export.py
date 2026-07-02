import streamlit as st
from datetime import date, timedelta
import csv
import io
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils.api_client import get_transactions, get_categories


def render():
    """Renderiza la página de exportar CSV."""
    st.header("📥 Exportar Datos")

    categories = get_categories()
    cat_map = {}
    if isinstance(categories, list):
        cat_map = {c["id"]: c["name"] for c in categories}

    st.subheader("📋 Exportar Transacciones")

    # Filtros de fecha
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Desde", value=date.today().replace(day=1) - timedelta(days=30))
    with col2:
        end_date = st.date_input("Hasta", value=date.today())

    # Filtro de tipo
    export_type = st.selectbox("Tipo de transacción", ["Todas", "Solo Ingresos", "Solo Gastos"])

    if st.button("📊 Vista Previa", use_container_width=True):
        transactions = get_transactions(start_date=start_date.isoformat(), end_date=end_date.isoformat())

        if not isinstance(transactions, list) or not transactions:
            st.warning("No hay transacciones en el rango seleccionado.")
            return

        # Filtrar por tipo
        if export_type == "Solo Ingresos":
            transactions = [t for t in transactions if t["type"] == "ingreso"]
        elif export_type == "Solo Gastos":
            transactions = [t for t in transactions if t["type"] == "gasto"]

        if not transactions:
            st.warning("No hay transacciones que coincidan con los filtros.")
            return

        # Mostrar preview
        st.write(f"**{len(transactions)} transacciones encontradas:**")

        # Tabla preview
        preview_data = []
        for t in transactions:
            preview_data.append({
                "Fecha": t["date"],
                "Descripción": t["description"],
                "Tipo": t["type"].capitalize(),
                "Categoría": cat_map.get(t["category_id"], "Otros"),
                "Monto": f"${t['amount']:,.2f}"
            })
        st.dataframe(preview_data, use_container_width=True)

        # Resumen
        total_income = sum(t["amount"] for t in transactions if t["type"] == "ingreso")
        total_expense = sum(t["amount"] for t in transactions if t["type"] == "gasto")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Ingresos", f"${total_income:,.2f}")
        with col2:
            st.metric("Gastos", f"${total_expense:,.2f}")
        with col3:
            st.metric("Balance", f"${total_income - total_expense:,.2f}")

        # Generar CSV
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Fecha", "Descripción", "Tipo", "Categoría", "Monto"])

        for t in transactions:
            writer.writerow([
                t["date"],
                t["description"],
                t["type"],
                cat_map.get(t["category_id"], "Otros"),
                t["amount"]
            ])

        csv_content = output.getvalue()

        st.download_button(
            label="⬇️ Descargar CSV",
            data=csv_content,
            file_name=f"transacciones_{start_date}_{end_date}.csv",
            mime="text/csv",
            use_container_width=True,
        )

    st.divider()

    # --- Resumen mensual ---
    st.subheader("📊 Exportar Resumen Mensual")

    all_transactions = get_transactions()
    if isinstance(all_transactions, list) and all_transactions:
        # Agrupar por mes
        monthly_summary = {}
        for t in all_transactions:
            month_key = t["date"][:7]
            if month_key not in monthly_summary:
                monthly_summary[month_key] = {"ingresos": 0, "gastos": 0, "transacciones": 0}
            monthly_summary[month_key]["transacciones"] += 1
            if t["type"] == "ingreso":
                monthly_summary[month_key]["ingresos"] += t["amount"]
            else:
                monthly_summary[month_key]["gastos"] += t["amount"]

        # Tabla de resumen
        summary_data = []
        for month, data in sorted(monthly_summary.items()):
            summary_data.append({
                "Mes": month,
                "Ingresos": f"${data['ingresos']:,.2f}",
                "Gastos": f"${data['gastos']:,.2f}",
                "Balance": f"${data['ingresos'] - data['gastos']:,.2f}",
                "# Transacciones": data['transacciones']
            })

        st.dataframe(summary_data, use_container_width=True)

        # CSV del resumen
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Mes", "Ingresos", "Gastos", "Balance", "Transacciones"])
        for month, data in sorted(monthly_summary.items()):
            writer.writerow([
                month,
                data["ingresos"],
                data["gastos"],
                data["ingresos"] - data["gastos"],
                data["transacciones"]
            ])

        st.download_button(
            label="⬇️ Descargar Resumen Mensual CSV",
            data=output.getvalue(),
            file_name=f"resumen_mensual.csv",
            mime="text/csv",
            use_container_width=True,
            key="download_summary"
        )
    else:
        st.info("No hay datos para generar resumen.")
