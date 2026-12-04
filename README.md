# Plantilla WebApp

Plantilla mínima y extensible para una aplicación web con **Flask**. Incluye
fábrica de aplicaciones, configuración por entorno, plantillas Jinja2, archivos
estáticos y pruebas automatizadas.

## Estructura

```text
Plantilla WebApp/
├── app/
│   ├── __init__.py        # create_app(): fábrica y registro de blueprints
│   ├── config.py          # configuración por entorno desde variables de entorno
│   ├── routes/
│   │   ├── __init__.py     # exporta el blueprint principal
│   │   └── home.py         # ruta de inicio
│   ├── templates/
│   │   ├── base.html       # plantilla base con bloques Jinja2
│   │   └── index.html      # página de inicio
│   └── static/
│       ├── css/style.css   # estilos base
│       ├── js/main.js      # punto de entrada de JavaScript
│       └── images/         # imágenes del sitio
├── tests/
│   ├── conftest.py         # fixtures compartidas (cliente de pruebas)
│   └── test_home.py        # pruebas de humo de la ruta principal
├── docs/
│   ├── comandos.md                        # recetario de comandos
│   ├── documentacion-tecnica.md           # documentación técnica con evidencias
│   ├── plantilla-documentacion-tecnica.md # formato estándar reutilizable
│   └── examples/                          # ejercicios de consola como referencia
├── .env.example            # variables de ejemplo, sin secretos reales
├── .gitignore              # secretos, bytecode, entornos y cachés
├── pyproject.toml          # dependencias, extras de desarrollo y herramientas
├── requirements.txt        # dependencias de ejecución
├── run.py                  # entrada para ejecución local
└── README.md               # documentación técnica del proyecto
```

## Índice de documentación

- [Documentación técnica (versión 1.0.0)](docs/documentacion-tecnica.md)
  - [1. Identificación del documento y datos del proyecto](docs/documentacion-tecnica.md#s1)
  - [2. Resumen ejecutivo](docs/documentacion-tecnica.md#s2)
  - [3. Función principal, alcance y exclusiones](docs/documentacion-tecnica.md#s3)
  - [4. Arquitectura con diagrama Mermaid y flujo principal](docs/documentacion-tecnica.md#s4)
  - [5. Estructura real del repositorio](docs/documentacion-tecnica.md#s5)
  - [6. Tecnologías, lenguajes, frameworks y dependencias](docs/documentacion-tecnica.md#s6)
  - [7. Bases de datos, integraciones y configuración por entorno](docs/documentacion-tecnica.md#s7)
  - [8. Instalación, ejecución, pruebas y despliegue](docs/documentacion-tecnica.md#s8)
  - [9. API/endpoints y comportamiento funcional relevante](docs/documentacion-tecnica.md#s9)
  - [10. Operación, seguridad, privacidad, respaldo y recuperación](docs/documentacion-tecnica.md#s10)
  - [11. Soporte técnico y procedimiento de reporte](docs/documentacion-tecnica.md#s11)
  - [12. Versión, fecha de actualización e historial de cambios](docs/documentacion-tecnica.md#s12)
- [Plantilla estándar de documentación técnica](docs/plantilla-documentacion-tecnica.md) — para futuros proyectos
- [Recetario de comandos](docs/comandos.md)
- [Ejercicios de consola](docs/examples/ejercicios.md)

## Inicio rápido

Requiere Python 3.10 o superior.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
copy .env.example .env
python run.py
```

La aplicación queda disponible en <http://127.0.0.1:5000/>.

## Configuración

La clase de configuración se elige con `FLASK_ENV` (`development`, `testing`,
`production`); si no se define, se usa `development`. `create_app()` también
acepta una clase de configuración directamente, lo que facilita las pruebas.
Los valores se leen de variables de entorno (`SECRET_KEY`, `FLASK_DEBUG`,
`PORT`). En producción, `SECRET_KEY` es obligatoria.

## Rutas

| Método | Ruta | Descripción |
| ------ | ---- | ----------- |
| GET | `/` | Página de inicio |

## Pruebas y calidad

```powershell
pytest
ruff check .
```

Para más recetas, consulta [`docs/comandos.md`](docs/comandos.md) y los
ejercicios en [`docs/examples/`](docs/examples/ejercicios.md). El detalle
técnico con evidencias de código y entorno está en
[`docs/documentacion-tecnica.md`](docs/documentacion-tecnica.md); para proyectos
futuros, usa [`docs/plantilla-documentacion-tecnica.md`](docs/plantilla-documentacion-tecnica.md).
