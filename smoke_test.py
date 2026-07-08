"""Prueba rápida para verificar que el prototipo está correctamente montado."""
from __future__ import annotations

from database import init_db, query_df, table_count
from seed_data import seed_initial_data


def main() -> None:
    init_db()
    seed_initial_data(force=False)

    required_tables = ["explotaciones", "ayudas", "requisitos", "documentos", "tareas", "faq"]
    for table in required_tables:
        count = table_count(table)
        print(f"{table}: {count} registros")
        if count == 0:
            raise RuntimeError(f"La tabla {table} no tiene datos de ejemplo")

    df = query_df(
        """
        SELECT t.descripcion, a.nombre AS ayuda
        FROM tareas t
        JOIN ayudas a ON a.id = t.ayuda_id
        LIMIT 3
        """
    )
    if df.empty:
        raise RuntimeError("No se han podido consultar tareas con ayuda asociada")

    print("Prueba rápida finalizada correctamente.")


if __name__ == "__main__":
    main()
