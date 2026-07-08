"""Capa de persistencia para AgroAyudas.

El prototipo utiliza SQLite por simplicidad, ya que no requiere instalar un servidor
de base de datos. La estructura se ha planteado para que pueda migrarse a MySQL o
PostgreSQL en una versión posterior.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any, Iterable

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "agroayudas.db"


def get_connection() -> sqlite3.Connection:
    """Devuelve una conexión SQLite con soporte básico de claves foráneas."""
    DATA_DIR.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db() -> None:
    """Crea las tablas necesarias si todavía no existen."""
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS explotaciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                provincia TEXT NOT NULL,
                comunidad TEXT NOT NULL,
                tipo_cultivo TEXT NOT NULL,
                superficie REAL NOT NULL,
                campana TEXT NOT NULL,
                titularidad TEXT NOT NULL,
                observaciones TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS ayudas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                categoria TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                fecha_inicio TEXT NOT NULL,
                fecha_fin TEXT NOT NULL,
                organismo TEXT NOT NULL,
                activa INTEGER NOT NULL DEFAULT 1
            );

            CREATE TABLE IF NOT EXISTS requisitos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ayuda_id INTEGER NOT NULL,
                descripcion TEXT NOT NULL,
                obligatorio INTEGER NOT NULL DEFAULT 1,
                FOREIGN KEY (ayuda_id) REFERENCES ayudas(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS documentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ayuda_id INTEGER NOT NULL,
                nombre TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                obligatorio INTEGER NOT NULL DEFAULT 1,
                FOREIGN KEY (ayuda_id) REFERENCES ayudas(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS tareas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ayuda_id INTEGER NOT NULL,
                descripcion TEXT NOT NULL,
                fecha_limite TEXT NOT NULL,
                estado TEXT NOT NULL DEFAULT 'Pendiente',
                evidencia TEXT,
                observaciones TEXT,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (ayuda_id) REFERENCES ayudas(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS faq (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pregunta TEXT NOT NULL,
                respuesta TEXT NOT NULL,
                categoria TEXT NOT NULL,
                palabras_clave TEXT NOT NULL
            );
            """
        )


def reset_db() -> None:
    """Elimina la base de datos local. Útil para reiniciar la demo."""
    if DB_PATH.exists():
        DB_PATH.unlink()
    init_db()


def table_count(table_name: str) -> int:
    """Devuelve el número de filas de una tabla conocida."""
    allowed = {"explotaciones", "ayudas", "requisitos", "documentos", "tareas", "faq"}
    if table_name not in allowed:
        raise ValueError(f"Tabla no permitida: {table_name}")
    with get_connection() as conn:
        return int(conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0])


def query_df(sql: str, params: Iterable[Any] | None = None) -> pd.DataFrame:
    """Ejecuta una consulta SELECT y devuelve un DataFrame."""
    with get_connection() as conn:
        return pd.read_sql_query(sql, conn, params=tuple(params or ()))


def execute(sql: str, params: Iterable[Any] | None = None) -> None:
    """Ejecuta una sentencia de modificación."""
    with get_connection() as conn:
        conn.execute(sql, tuple(params or ()))
        conn.commit()


def executemany(sql: str, rows: list[tuple[Any, ...]]) -> None:
    """Ejecuta una sentencia para múltiples filas."""
    with get_connection() as conn:
        conn.executemany(sql, rows)
        conn.commit()
