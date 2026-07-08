# AgroAyudas MVP

Prototipo de aplicación para el TFG **"AgroAyudas: Asistente agrícola para ayudas, cuaderno digital, plazos y alertas"**.

El objetivo del prototipo es demostrar un flujo sencillo de gestión de ayudas y cumplimiento documental:

1. Perfil de explotación.
2. Catálogo de ayudas/casos de cumplimiento.
3. Requisitos y documentación asociada.
4. Checklist de tareas y evidencias.
5. Plazos y alertas internas.
6. FAQ/asistente basado en búsqueda local.

> La aplicación trabaja con datos ficticios y no sustituye soluciones oficiales, plataformas de la administración ni asesoramiento profesional.

## Tecnologías

- Python
- Streamlit
- SQLite
- pandas

## Instalación en Windows

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python seed_data.py --reset
streamlit run app.py
```

## Instalación en macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python seed_data.py --reset
streamlit run app.py
```

## Estructura

```text
agroayudas_mvp_revisado/
├── app.py
├── database.py
├── seed_data.py
├── smoke_test.py
├── requirements.txt
├── data/
│   └── agroayudas.db (se genera automáticamente)
└── modules/
    ├── dashboard.py
    ├── explotacion.py
    ├── ayudas.py
    ├── checklist.py
    ├── plazos.py
    └── faq.py
```

## Reiniciar datos de ejemplo

```bash
python seed_data.py --reset
```

## Comprobar que el proyecto carga correctamente

```bash
python smoke_test.py
```

Si el test finaliza correctamente, la base de datos y los módulos principales están disponibles.
