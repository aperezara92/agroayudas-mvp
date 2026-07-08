"""Gestión de checklist, tareas y evidencias."""
from __future__ import annotations

import streamlit as st

from database import execute, query_df
from modules.common import estado_icono, plazo_status

ESTADOS = ["Pendiente", "En curso", "Completada", "Bloqueada"]


def render() -> None:
    st.header("Checklist de tareas y evidencias")
    st.write(
        "Seguimiento operativo de tareas asociadas a ayudas y registros. "
        "El flujo principal es: requisito → tarea → evidencia → estado."
    )

    tareas_df = query_df(
        """
        SELECT t.id, a.nombre AS ayuda, a.categoria, t.descripcion, t.fecha_limite,
               t.estado, COALESCE(t.evidencia, '') AS evidencia, COALESCE(t.observaciones, '') AS observaciones
        FROM tareas t
        JOIN ayudas a ON a.id = t.ayuda_id
        ORDER BY t.fecha_limite ASC
        """
    )

    if tareas_df.empty:
        st.info("No hay tareas creadas.")
    else:
        display_df = tareas_df.copy()
        display_df["situacion"] = display_df["fecha_limite"].apply(lambda x: plazo_status(x)[0])
        display_df["estado"] = display_df["estado"].apply(lambda x: f"{estado_icono(x)} {x}")
        st.dataframe(
            display_df[["ayuda", "categoria", "descripcion", "fecha_limite", "estado", "situacion", "evidencia"]],
            use_container_width=True,
            hide_index=True,
        )

    st.subheader("Actualizar tarea")
    if not tareas_df.empty:
        opciones = {f"#{row.id} - {row.descripcion[:80]}": int(row.id) for row in tareas_df.itertuples()}
        seleccion = st.selectbox("Tarea", list(opciones.keys()))
        tarea_id = opciones[seleccion]
        tarea = tareas_df[tareas_df["id"] == tarea_id].iloc[0]

        with st.form("form_actualizar_tarea"):
            estado_actual = tarea["estado"] if tarea["estado"] in ESTADOS else "Pendiente"
            nuevo_estado = st.selectbox("Estado", ESTADOS, index=ESTADOS.index(estado_actual))
            evidencia = st.text_input("Evidencia/documento asociado", value=tarea["evidencia"])
            observaciones = st.text_area("Observaciones", value=tarea["observaciones"])
            submitted = st.form_submit_button("Guardar cambios")

        if submitted:
            execute(
                """
                UPDATE tareas
                SET estado=?, evidencia=?, observaciones=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
                """,
                (nuevo_estado, evidencia, observaciones, tarea_id),
            )
            st.success("Tarea actualizada correctamente.")

    st.subheader("Crear nueva tarea")
    ayudas_df = query_df("SELECT id, nombre FROM ayudas WHERE activa=1 ORDER BY nombre")
    if ayudas_df.empty:
        st.warning("No hay ayudas disponibles para asociar tareas.")
        return
    opciones_ayudas = {row.nombre: int(row.id) for row in ayudas_df.itertuples()}
    with st.form("form_nueva_tarea"):
        ayuda_nombre = st.selectbox("Ayuda/caso", list(opciones_ayudas.keys()))
        descripcion = st.text_area("Descripción de la tarea")
        fecha_limite = st.date_input("Fecha límite")
        estado = st.selectbox("Estado inicial", ESTADOS)
        evidencia = st.text_input("Evidencia inicial (opcional)")
        observaciones = st.text_area("Observaciones (opcional)")
        submitted = st.form_submit_button("Crear tarea")
    if submitted:
        if not descripcion.strip():
            st.error("La descripción de la tarea es obligatoria.")
        else:
            execute(
                """
                INSERT INTO tareas (ayuda_id, descripcion, fecha_limite, estado, evidencia, observaciones)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (opciones_ayudas[ayuda_nombre], descripcion, str(fecha_limite), estado, evidencia, observaciones),
            )
            st.success("Tarea creada correctamente.")
