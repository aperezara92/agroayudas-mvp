"""Panel principal del prototipo."""
from __future__ import annotations

import pandas as pd
import streamlit as st

from database import query_df
from modules.common import plazo_status


def render() -> None:
    st.header("Panel principal")
    st.write(
        "Resumen general del estado de ayudas, documentación, tareas y próximos plazos del prototipo."
    )

    ayudas_df = query_df("SELECT * FROM ayudas WHERE activa = 1")
    tareas_df = query_df(
        """
        SELECT t.id, a.nombre AS ayuda, t.descripcion, t.fecha_limite, t.estado, t.evidencia
        FROM tareas t
        JOIN ayudas a ON a.id = t.ayuda_id
        ORDER BY t.fecha_limite ASC
        """
    )

    total_ayudas = len(ayudas_df)
    pendientes = int((tareas_df["estado"] == "Pendiente").sum()) if not tareas_df.empty else 0
    en_curso = int((tareas_df["estado"] == "En curso").sum()) if not tareas_df.empty else 0
    completadas = int((tareas_df["estado"] == "Completada").sum()) if not tareas_df.empty else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Ayudas/casos", total_ayudas)
    c2.metric("Tareas pendientes", pendientes)
    c3.metric("Tareas en curso", en_curso)
    c4.metric("Tareas completadas", completadas)

    st.subheader("Próximos plazos")
    if tareas_df.empty:
        st.info("No hay tareas cargadas.")
    else:
        alertas = tareas_df.copy()
        status = alertas["fecha_limite"].apply(plazo_status)
        alertas["situacion"] = status.apply(lambda x: x[0])
        alertas["dias_restantes"] = status.apply(lambda x: x[1])
        alertas = alertas.sort_values(["dias_restantes", "fecha_limite"], na_position="last")
        st.dataframe(
            alertas[["ayuda", "descripcion", "fecha_limite", "estado", "situacion", "dias_restantes"]],
            use_container_width=True,
            hide_index=True,
        )

    st.subheader("Distribución de tareas por estado")
    if not tareas_df.empty:
        counts = tareas_df.groupby("estado").size().reset_index(name="total")
        st.bar_chart(counts.set_index("estado"))

    st.subheader("Lectura del panel")
    st.write(
        "Este panel permite identificar rápidamente si existen tareas sin completar, documentos pendientes o plazos próximos. "
        "En una versión productiva podría conectarse con notificaciones por correo electrónico o avisos push."
    )
