"""Asistente FAQ basado en búsqueda local."""
from __future__ import annotations

import re

import pandas as pd
import streamlit as st

from database import query_df


def normalize(text: str) -> set[str]:
    cleaned = re.sub(r"[^a-záéíóúüñ0-9 ]", " ", text.lower())
    tokens = {token for token in cleaned.split() if len(token) > 2}
    return tokens


def search_faq(query: str, faq_df: pd.DataFrame) -> pd.DataFrame:
    query_tokens = normalize(query)
    if not query_tokens:
        return faq_df.iloc[0:0]

    rows = []
    for row in faq_df.itertuples(index=False):
        text = f"{row.pregunta} {row.respuesta} {row.categoria} {row.palabras_clave}"
        tokens = normalize(text)
        score = len(query_tokens.intersection(tokens))
        if score > 0:
            rows.append({"score": score, **row._asdict()})

    if not rows:
        return faq_df.iloc[0:0]
    result = pd.DataFrame(rows).sort_values("score", ascending=False)
    return result


def render() -> None:
    st.header("FAQ / Asistente de consultas")
    st.write(
        "Buscador local sobre una base de conocimiento ficticia. "
        "Se plantea como alternativa sencilla a un chatbot con IA generativa."
    )

    faq_df = query_df("SELECT id, pregunta, respuesta, categoria, palabras_clave FROM faq ORDER BY categoria, pregunta")

    consulta = st.text_input("Escribe una consulta", placeholder="Ejemplo: qué es el CUE")
    if consulta:
        resultados = search_faq(consulta, faq_df)
        if resultados.empty:
            st.info("No se han encontrado respuestas relacionadas. Prueba con otros términos.")
        else:
            st.subheader("Resultados")
            for row in resultados.itertuples(index=False):
                with st.container(border=True):
                    st.markdown(f"**{row.pregunta}**")
                    st.caption(f"Categoría: {row.categoria} · coincidencias: {row.score}")
                    st.write(row.respuesta)

    with st.expander("Ver base de conocimiento completa"):
        st.dataframe(faq_df[["pregunta", "respuesta", "categoria"]], use_container_width=True, hide_index=True)
