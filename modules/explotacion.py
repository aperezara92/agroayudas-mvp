"""Gestión del perfil de explotación."""
from __future__ import annotations

import streamlit as st

from database import execute, query_df


def render() -> None:
    st.header("Perfil de explotación")
    st.write(
        "Datos generales de la explotación utilizados para contextualizar ayudas, requisitos y tareas. "
        "En este MVP se trabaja con datos ficticios."
    )

    df = query_df("SELECT * FROM explotaciones ORDER BY id LIMIT 1")
    if df.empty:
        current = None
        st.info("No existe explotación cargada. Completa el formulario para crear una.")
    else:
        current = df.iloc[0].to_dict()
        st.subheader("Explotación actual")
        st.dataframe(
            df[["nombre", "provincia", "comunidad", "tipo_cultivo", "superficie", "campana", "titularidad"]],
            use_container_width=True,
            hide_index=True,
        )

    st.subheader("Editar datos")
    with st.form("form_explotacion"):
        nombre = st.text_input("Nombre", value=(current or {}).get("nombre", ""))
        provincia = st.text_input("Provincia", value=(current or {}).get("provincia", ""))
        comunidad = st.text_input("Comunidad autónoma", value=(current or {}).get("comunidad", ""))
        tipo_cultivo = st.text_input("Tipo de cultivo", value=(current or {}).get("tipo_cultivo", ""))
        superficie = st.number_input(
            "Superficie (ha)", min_value=0.0, step=0.5, value=float((current or {}).get("superficie", 0.0))
        )
        campana = st.text_input("Campaña", value=(current or {}).get("campana", "2026"))
        titularidad = st.selectbox(
            "Titularidad",
            ["Persona física", "Sociedad", "Comunidad de bienes", "Otro"],
            index=["Persona física", "Sociedad", "Comunidad de bienes", "Otro"].index((current or {}).get("titularidad", "Persona física"))
            if (current or {}).get("titularidad", "Persona física") in ["Persona física", "Sociedad", "Comunidad de bienes", "Otro"]
            else 0,
        )
        observaciones = st.text_area("Observaciones", value=(current or {}).get("observaciones", ""))
        submitted = st.form_submit_button("Guardar perfil")

    if submitted:
        if not nombre.strip() or not provincia.strip() or not comunidad.strip() or not tipo_cultivo.strip():
            st.error("Completa los campos obligatorios antes de guardar.")
            return
        if current:
            execute(
                """
                UPDATE explotaciones
                SET nombre=?, provincia=?, comunidad=?, tipo_cultivo=?, superficie=?, campana=?, titularidad=?, observaciones=?
                WHERE id=?
                """,
                (nombre, provincia, comunidad, tipo_cultivo, superficie, campana, titularidad, observaciones, current["id"]),
            )
        else:
            execute(
                """
                INSERT INTO explotaciones
                    (nombre, provincia, comunidad, tipo_cultivo, superficie, campana, titularidad, observaciones)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (nombre, provincia, comunidad, tipo_cultivo, superficie, campana, titularidad, observaciones),
            )
        st.success("Perfil guardado correctamente. Actualiza la página o cambia de sección para ver los cambios.")
