import streamlit as st
from datetime import date, timedelta
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from frontend.utils.api_client import (
    get_goals, create_goal, delete_goal, add_goal_contribution, get_goal_progress
)


def render():
    """Renderiza la página de metas de ahorro."""
    st.header("🎯 Metas de Ahorro")

    # --- Crear meta ---
    st.subheader("➕ Nueva Meta")

    with st.form("new_goal", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Nombre de la meta", placeholder="Ej: Vacaciones, Auto nuevo...")
            target_amount = st.number_input("Monto Objetivo ($)", min_value=1.0, step=100.0, value=1000.0)
        with col2:
            deadline = st.date_input("Fecha límite", value=date.today() + timedelta(days=180))
            current_amount = st.number_input("Monto Inicial ($)", min_value=0.0, step=10.0, value=0.0)

        submitted = st.form_submit_button("💾 Crear Meta", use_container_width=True)

        if submitted:
            if not name.strip():
                st.error("El nombre es obligatorio.")
            else:
                result = create_goal(
                    name=name,
                    target_amount=target_amount,
                    deadline=deadline.isoformat(),
                    current_amount=current_amount
                )
                if isinstance(result, dict) and "error" not in result:
                    st.success("✅ Meta creada correctamente.")
                    st.rerun()
                else:
                    st.error(f"Error: {result.get('detail', 'No se pudo crear')}")

    st.divider()

    # --- Listar metas con progreso ---
    st.subheader("📋 Mis Metas")

    goals = get_goals()

    if not isinstance(goals, list) or not goals:
        st.info("No tienes metas de ahorro. ¡Crea una arriba!")
        return

    for goal in goals:
        progress = get_goal_progress(goal["id"])

        if not isinstance(progress, dict) or "error" in progress:
            continue

        with st.container():
            # Header de la meta
            col1, col2 = st.columns([4, 1])
            with col1:
                status_icon = "✅" if progress["is_completed"] else "⏰" if progress["is_overdue"] else "🎯"
                st.write(f"{status_icon} **{progress['name']}**")
            with col2:
                if st.button("🗑️", key=f"del_goal_{goal['id']}"):
                    delete_goal(goal["id"])
                    st.rerun()

            # Barra de progreso
            pct = min(progress["progress_percentage"] / 100, 1.0)
            st.progress(pct, text=f"{progress['progress_percentage']}% completado")

            # Detalles
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Acumulado", f"${progress['current_amount']:,.2f}")
            with col2:
                st.metric("Objetivo", f"${progress['target_amount']:,.2f}")
            with col3:
                if not progress["is_completed"]:
                    st.metric("Falta/mes", f"${progress['monthly_needed']:,.2f}")
                else:
                    st.metric("Estado", "¡Completada! 🎉")

            # Info adicional
            if not progress["is_completed"]:
                st.caption(
                    f"📅 Faltan {progress['days_remaining']} días · "
                    f"Restante: ${progress['remaining']:,.2f}"
                )

            # Formulario para contribuir
            if not progress["is_completed"]:
                with st.expander("💵 Agregar Contribución"):
                    with st.form(f"contribute_{goal['id']}"):
                        col_a, col_b = st.columns(2)
                        with col_a:
                            contrib_amount = st.number_input(
                                "Monto", min_value=0.01, step=10.0, value=50.0,
                                key=f"contrib_amount_{goal['id']}"
                            )
                        with col_b:
                            contrib_date = st.date_input(
                                "Fecha", value=date.today(),
                                key=f"contrib_date_{goal['id']}"
                            )

                        if st.form_submit_button("Contribuir"):
                            result = add_goal_contribution(
                                goal_id=goal["id"],
                                amount=contrib_amount,
                                contribution_date=contrib_date.isoformat()
                            )
                            if isinstance(result, dict) and "error" not in result:
                                st.success(f"✅ +${contrib_amount:,.2f} agregado. Nuevo total: ${result['new_total']:,.2f}")
                                st.rerun()
                            else:
                                st.error("No se pudo registrar la contribución.")

            st.divider()
