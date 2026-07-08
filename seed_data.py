"""Carga de datos ficticios para la demo AgroAyudas."""
from __future__ import annotations

import argparse

from database import execute, executemany, init_db, reset_db, table_count


def seed_initial_data(force: bool = False) -> None:
    """Inserta datos ficticios si la base de datos está vacía.

    Args:
        force: si es True, elimina la base de datos y vuelve a cargar los datos.
    """
    if force:
        reset_db()
    else:
        init_db()

    if table_count("ayudas") > 0:
        return

    execute(
        """
        INSERT INTO explotaciones
            (nombre, provincia, comunidad, tipo_cultivo, superficie, campana, titularidad, observaciones)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            "Explotación Demo La Vega",
            "Madrid",
            "Comunidad de Madrid",
            "Cereal de secano y olivar",
            42.5,
            "2026",
            "Persona física",
            "Datos ficticios creados para validar el prototipo sin tratar información real.",
        ),
    )

    ayudas = [
        (
            "Ayuda básica a la renta para la sostenibilidad",
            "PAC",
            "Ayuda orientativa de la PAC asociada a la renta agraria. Se utiliza en el prototipo como caso de uso documental y de plazos.",
            "2026-02-01",
            "2026-04-30",
            "Administración agraria competente",
            1,
        ),
        (
            "Eco-régimen: prácticas beneficiosas para clima y medioambiente",
            "PAC",
            "Ayuda vinculada al cumplimiento de prácticas agrarias sostenibles. En el prototipo permite relacionar requisitos, evidencias y fechas.",
            "2026-02-01",
            "2026-04-30",
            "Administración agraria competente",
            1,
        ),
        (
            "Registro de actuaciones del Cuaderno de Explotación",
            "CUE/SIEX",
            "Caso de uso ficticio para controlar tareas relacionadas con anotaciones de explotación, fertilización y tratamientos.",
            "2026-01-01",
            "2026-12-31",
            "Titular de la explotación",
            1,
        ),
        (
            "Ayuda a la incorporación de jóvenes agricultores",
            "Desarrollo rural",
            "Ayuda de ejemplo para mostrar cómo se gestionarían requisitos específicos, documentación y seguimiento de estado.",
            "2026-03-01",
            "2026-06-15",
            "Comunidad autónoma",
            1,
        ),
    ]
    executemany(
        """
        INSERT INTO ayudas
            (nombre, categoria, descripcion, fecha_inicio, fecha_fin, organismo, activa)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        ayudas,
    )

    requisitos = [
        (1, "Disponer de identificación del titular y datos básicos de la explotación.", 1),
        (1, "Comprobar superficies declaradas y compatibilidad con la campaña.", 1),
        (1, "Revisar que la solicitud se presenta dentro del plazo establecido.", 1),
        (2, "Identificar las parcelas y prácticas sostenibles aplicables.", 1),
        (2, "Conservar evidencias de las prácticas realizadas durante la campaña.", 1),
        (3, "Registrar actuaciones relevantes de la explotación de forma ordenada.", 1),
        (3, "Mantener trazabilidad de fechas, parcelas, productos y observaciones.", 1),
        (4, "Aportar documentación acreditativa de edad, titularidad y plan empresarial.", 1),
        (4, "Revisar requisitos específicos definidos por la comunidad autónoma.", 1),
    ]
    executemany(
        "INSERT INTO requisitos (ayuda_id, descripcion, obligatorio) VALUES (?, ?, ?)",
        requisitos,
    )

    documentos = [
        (1, "Identificación del titular", "Documento identificativo o datos fiscales del titular.", 1),
        (1, "Relación de parcelas", "Listado de parcelas/superficies incluidas en la solicitud.", 1),
        (2, "Justificante de práctica sostenible", "Evidencia de la práctica declarada para el eco-régimen.", 1),
        (3, "Registro de actuaciones", "Resumen o exportación de actuaciones anotadas en la campaña.", 1),
        (3, "Evidencia de tratamientos/fertilización", "Documentación justificativa de operaciones relevantes.", 0),
        (4, "Plan empresarial", "Documento de planificación de la incorporación.", 1),
        (4, "Acreditación de titularidad", "Documento que acredite la relación con la explotación.", 1),
    ]
    executemany(
        """
        INSERT INTO documentos (ayuda_id, nombre, descripcion, obligatorio)
        VALUES (?, ?, ?, ?)
        """,
        documentos,
    )

    tareas = [
        (1, "Revisar datos de la explotación antes de preparar la solicitud PAC.", "2026-03-15", "Pendiente", "", ""),
        (1, "Preparar relación de parcelas y superficies declaradas.", "2026-03-25", "En curso", "parcelas_2026.xlsx", "Pendiente de revisar superficies."),
        (1, "Validar documentación básica del titular.", "2026-04-10", "Completada", "dni_titular_demo.pdf", "Validación ficticia para la demo."),
        (2, "Identificar prácticas sostenibles aplicables al eco-régimen.", "2026-03-20", "Pendiente", "", ""),
        (2, "Adjuntar evidencias de prácticas sostenibles realizadas.", "2026-04-20", "Pendiente", "", ""),
        (3, "Registrar operación de fertilización de campaña.", "2026-05-10", "Pendiente", "", ""),
        (3, "Revisar registros del cuaderno de explotación antes del cierre anual.", "2026-11-30", "Pendiente", "", ""),
        (4, "Recopilar documentación para incorporación de joven agricultor.", "2026-05-15", "Pendiente", "", ""),
    ]
    executemany(
        """
        INSERT INTO tareas
            (ayuda_id, descripcion, fecha_limite, estado, evidencia, observaciones)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        tareas,
    )

    faqs = [
        (
            "¿Qué es AgroAyudas?",
            "AgroAyudas es un prototipo de asistente para organizar ayudas, requisitos, documentos, plazos y tareas de cumplimiento agrícola.",
            "General",
            "agroayudas asistente prototipo ayudas requisitos documentos plazos",
        ),
        (
            "¿Qué es la PAC?",
            "La Política Agraria Común agrupa ayudas y medidas de apoyo al sector agrario. En el prototipo se utiliza como contexto para organizar solicitudes y documentación.",
            "PAC",
            "pac politica agraria comun ayudas solicitud documentacion",
        ),
        (
            "¿Qué es el CUE?",
            "El Cuaderno de Explotación o Cuaderno Digital de Explotación permite registrar actuaciones relevantes de una explotación. AgroAyudas no sustituye a soluciones oficiales, pero ayuda a organizar tareas y evidencias relacionadas.",
            "CUE/SIEX",
            "cue cuaderno digital explotacion siex registros fertilizacion tratamientos",
        ),
        (
            "¿La aplicación presenta solicitudes oficiales?",
            "No. El MVP solo ayuda a preparar, ordenar y revisar información. La presentación oficial ante la administración queda fuera del alcance del prototipo.",
            "Alcance",
            "presentacion oficial administracion alcance mvp limitaciones",
        ),
        (
            "¿Qué datos utiliza la demo?",
            "La demo utiliza datos ficticios para evitar tratar información personal o sensible de terceros.",
            "Privacidad",
            "datos ficticios privacidad rgpd demo",
        ),
    ]
    executemany(
        "INSERT INTO faq (pregunta, respuesta, categoria, palabras_clave) VALUES (?, ?, ?, ?)",
        faqs,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Carga datos ficticios para AgroAyudas")
    parser.add_argument("--reset", action="store_true", help="Recrear la base de datos desde cero")
    args = parser.parse_args()
    seed_initial_data(force=args.reset)
    print("Base de datos inicializada correctamente.")


if __name__ == "__main__":
    main()
