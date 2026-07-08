"""Aplicación principal de AgroAyudas.

Ejecutar con:
    streamlit run app.py
"""
from __future__ import annotations

import streamlit as st

from database import init_db
from seed_data import seed_initial_data
from modules import ayudas, checklist, dashboard, explotacion, faq, plazos

APP_TITLE = "AgroAyudas"
APP_SUBTITLE = "Asistente agrícola para ayudas, cuaderno digital, plazos y alertas"


def configure_page() -> None:
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="🌾",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def initialize_app() -> None:
    init_db()
    seed_initial_data(force=False)


def render_sidebar() -> str:
    st.sidebar.title("🌾 AgroAyudas")
    st.sidebar.caption("MVP - Trabajo Fin de Grado")
    page = st.sidebar.radio(
        "Navegación",
        [
            "Panel principal",
            "Perfil de explotación",
            "Ayudas y requisitos",
            "Checklist",
            "Plazos y alertas",
            "FAQ / Asistente",
        ],
    )

    st.sidebar.divider()
    st.sidebar.info(
        "Prototipo con datos ficticios. No sustituye herramientas oficiales ni asesoramiento profesional."
    )
    return page


def main() -> None:
    configure_page()
    initialize_app()

    page = render_sidebar()
    st.title(APP_TITLE)
    st.caption(APP_SUBTITLE)

    if page == "Panel principal":
        dashboard.render()
    elif page == "Perfil de explotación":
        explotacion.render()
    elif page == "Ayudas y requisitos":
        ayudas.render()
    elif page == "Checklist":
        checklist.render()
    elif page == "Plazos y alertas":
        plazos.render()
    elif page == "FAQ / Asistente":
        faq.render()


if __name__ == "__main__":
    main()
