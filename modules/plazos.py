"""Visualización de plazos y alertas internas."""
from __future__ import annotations

import streamlit as st

from database import query_df
from modules.common import plazo_status


def render() -> None:
    st.header("Plazos y alertas")
    st.write(
        "Alertas internas calculadas a partir de las fechas límite de las tareas. "
        "No se envían correos ni notificaciones externas en este MVP."
    )

    df = query_df(
        """
        SELECT t.id, a.nombre AS ayuda, a.categoria, t.descripcion, t.fecha_limite, t.estado
        FROM tareas t
        JOIN ayudas a ON a.id = t.ayuda_id
        ORDER BY t.fecha_limite ASC
        """
    )

    if df.empty:
        st.info("No hay plazos registrados.")
        return

    status = df["fecha_limite"].apply(plazo_status)
    df["situacion"] = status.apply(lambda x: x[0])
    df["dias_restantes"] = status.apply(lambda x: x[1])

    situacion = st.multiselect(
        "Filtrar por situación",
        ["Vencido", "Urgente", "Próximo", "Sin riesgo inmediato"],
        default=["Vencido", "Urgente", "Próximo", "Sin riesgo inmediato"],
    )
    filtered = df[df["situacion"].isin(situacion)].copy()

    st.dataframe(
        filtered[["ayuda", "categoria", "descripcion", "fecha_limite", "estado", "situacion", "dias_restantes"]],
        use_container_width=True,
        hide_index=True,
    )

    urgentes = filtered[filtered["situacion"].isin(["Vencido", "Urgente"])]
    if not urgentes.empty:
        st.warning("Existen tareas vencidas o urgentes que requieren revisión.")
    else:
        st.success("No existen tareas vencidas ni urgentes en el filtro actual.")

    st.subheader("Criterio de clasificación")
    st.markdown(
        """
        - **Vencido**: la fecha límite ya ha pasado.
        - **Urgente**: quedan 7 días o menos.
        - **Próximo**: quedan entre 8 y 30 días.
        - **Sin riesgo inmediato**: quedan más de 30 días.
        """
    )
