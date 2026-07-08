"""Catálogo de ayudas, requisitos y documentos."""
from __future__ import annotations

import streamlit as st

from database import execute, query_df


def render() -> None:
    st.header("Ayudas y requisitos")
    st.write(
        "Catálogo de ayudas y casos de cumplimiento utilizados por el prototipo. "
        "Permite consultar requisitos y documentación asociada."
    )

    ayudas_df = query_df(
        "SELECT id, nombre, categoria, descripcion, fecha_inicio, fecha_fin, organismo FROM ayudas WHERE activa=1 ORDER BY categoria, nombre"
    )
    st.subheader("Catálogo")
    st.dataframe(ayudas_df, use_container_width=True, hide_index=True)

    if ayudas_df.empty:
        st.info("No hay ayudas cargadas.")
        return

    opciones = {f"{row.nombre} ({row.categoria})": int(row.id) for row in ayudas_df.itertuples()}
    seleccion = st.selectbox("Selecciona una ayuda/caso para ver su detalle", list(opciones.keys()))
    ayuda_id = opciones[seleccion]

    detalle = query_df("SELECT * FROM ayudas WHERE id=?", [ayuda_id]).iloc[0]
    st.subheader("Detalle")
    st.write(f"**Categoría:** {detalle['categoria']}")
    st.write(f"**Organismo/responsable:** {detalle['organismo']}")
    st.write(f"**Plazo:** {detalle['fecha_inicio']} a {detalle['fecha_fin']}")
    st.write(detalle["descripcion"])

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Requisitos")
        req_df = query_df(
            "SELECT descripcion, CASE obligatorio WHEN 1 THEN 'Sí' ELSE 'No' END AS obligatorio FROM requisitos WHERE ayuda_id=?",
            [ayuda_id],
        )
        st.dataframe(req_df, use_container_width=True, hide_index=True)

    with col2:
        st.subheader("Documentos")
        doc_df = query_df(
            "SELECT nombre, descripcion, CASE obligatorio WHEN 1 THEN 'Sí' ELSE 'No' END AS obligatorio FROM documentos WHERE ayuda_id=?",
            [ayuda_id],
        )
        st.dataframe(doc_df, use_container_width=True, hide_index=True)

    with st.expander("Añadir nueva ayuda/caso de cumplimiento"):
        with st.form("form_ayuda"):
            nombre = st.text_input("Nombre de la ayuda/caso")
            categoria = st.text_input("Categoría", value="PAC")
            descripcion = st.text_area("Descripción")
            fecha_inicio = st.date_input("Fecha de inicio")
            fecha_fin = st.date_input("Fecha fin")
            organismo = st.text_input("Organismo/responsable", value="Administración agraria competente")
            submitted = st.form_submit_button("Crear ayuda")
        if submitted:
            if not nombre.strip() or not descripcion.strip():
                st.error("El nombre y la descripción son obligatorios.")
            else:
                execute(
                    """
                    INSERT INTO ayudas (nombre, categoria, descripcion, fecha_inicio, fecha_fin, organismo, activa)
                    VALUES (?, ?, ?, ?, ?, ?, 1)
                    """,
                    (nombre, categoria, descripcion, str(fecha_inicio), str(fecha_fin), organismo),
                )
                st.success("Ayuda creada. Cambia de sección o recarga para verla en el catálogo.")
