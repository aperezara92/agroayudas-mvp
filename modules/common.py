"""Funciones comunes para módulos de Streamlit."""
from __future__ import annotations

from datetime import date, datetime


def parse_date(value: str) -> date | None:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except Exception:
        return None


def plazo_status(fecha_limite: str) -> tuple[str, int | None]:
    """Devuelve estado textual y días restantes hasta una fecha límite."""
    limit = parse_date(fecha_limite)
    if not limit:
        return "Fecha no válida", None
    days = (limit - date.today()).days
    if days < 0:
        return "Vencido", days
    if days <= 7:
        return "Urgente", days
    if days <= 30:
        return "Próximo", days
    return "Sin riesgo inmediato", days


def estado_icono(estado: str) -> str:
    return {
        "Pendiente": "⏳",
        "En curso": "🟡",
        "Completada": "✅",
        "Bloqueada": "⛔",
    }.get(estado, "•")
