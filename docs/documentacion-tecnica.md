# Plantilla WebApp — Documentación técnica

> Documento generado con el formato estándar descrito en
> [`plantilla-documentacion-tecnica.md`](plantilla-documentacion-tecnica.md).
> Cada dato incluye su evidencia: ruta de código con línea, comando ejecutado o
> salida del entorno. No se incluyen credenciales reales.

**Índice:** [1](#s1) · [2](#s2) · [3](#s3) · [4](#s4) · [5](#s5) · [6](#s6) ·
[7](#s7) · [8](#s8) · [9](#s9) · [10](#s10) · [11](#s11) · [12](#s12)

<a id="s1"></a>

## 1. Identificación del documento y datos del proyecto

| Campo | Valor | Evidencia |
| --- | --- | --- |
| Código del documento | `DOC-TEC-PWEBAPP-001` | Convención de esta plantilla (`docs/plantilla-documentacion-tecnica.md`) |
| Título | Plantilla WebApp — Documentación técnica | Este archivo |
| Versión | `1.0.0` | Sección 12 de este documento |
| Fecha de actualización | `2026-12-03` | Sección 12 de este documento |
| Estado | Vigente | Este documento es la fuente técnica actual |
| Responsable | Equipo de desarrollo (rol, sin datos personales) | Convención de propiedad de la plantilla |
| Proyecto | `plantilla-webapp`, versión `0.1.0` | `pyproject.toml` `[project]`; `pip show plantilla-webapp` → `Required-by: plantilla-webapp` |
| Ruta raíz | `C:\Users\Estudiante\Documents\plantilla webapp` | Salida de `Get-Location` |
| Control de versiones | Sin repositorio Git inicializado | `Test-Path .git` → `False`; entorno: `Is directory a git repo: no` |
| Sistema operativo | `Windows-10-10.0.19045-SP0` | `platform.platform()` |
| Intérprete de referencia | Python `3.14.5` | `sys.version.split()[0]` desde `.venv` |

<a id="s2"></a>

## 2. Resumen ejecutivo

Plantilla WebApp es una aplicación Flask mínima orientada a servir como base
inicial para proyectos web. Expone una única página de inicio renderizada con
Jinja2, organiza el código mediante el patrón *application factory*, selecciona
la configuración desde variables de entorno e incluye una pequeña suite de
pruebas de humo con pytest. No incorpora persistencia, autenticación ni
integraciones externas: su valor está en la estructura reproducible y en la
separación entre configuración, rutas, plantillas y archivos estáticos. El
entorno validado usa Python 3.14.5 y Flask 3.1.3, con 3 pruebas superadas.

Evidencia: `app/__init__.py:10-28`, `app/routes/home.py:8-11`,
`app/config.py:8-54`, `tests/test_home.py:4-16`; salida de
`.\.venv\Scripts\python.exe -m pytest -q` → `3 passed in 0.18s`.

<a id="s3"></a>

## 3. Función principal, alcance y exclusiones

**Función principal.** Crear y servir una aplicación web Flask básica cuya
página de inicio se renderiza desde plantillas Jinja2 y cuya configuración se
resuelve por entorno. Evidencia: `app/__init__.py:22-28`,
`app/routes/home.py:8-11`.

**Alcance incluido**

- Fábrica de aplicaciones con registro de blueprints — `app/__init__.py:10-28`.
- Configuración por entorno (desarrollo, pruebas, producción) —
  `app/config.py:17-54`.
- Ruta de inicio y plantilla base con bloques Jinja2 —
  `app/routes/home.py:8-11`, `app/templates/base.html`, `app/templates/index.html`.
- Archivos estáticos (CSS, JavaScript, imágenes) — `app/static/`.
- Pruebas de humo con cliente de pruebas — `tests/conftest.py:11-22`,
  `tests/test_home.py:4-16`.
- Documentación técnica y recetario de comandos — `docs/`.

**Exclusiones (fuera de alcance)**

- Base de datos y ORM: no hay dependencias de persistencia en
  `requirements.txt:1` ni código de acceso a datos en `app/`.
- Autenticación, autorización y formularios: no hay blueprints ni módulos
  relacionados; el único blueprint es `main` (`app/routes/__init__.py:5`).
- API JSON / REST: la única ruta devuelve HTML (`app/routes/home.py:11`).
- Despliegue automatizado: no hay `Dockerfile`, `Procfile` ni pipeline en el
  listado de archivos del repositorio.
- Internacionalización y recolección de datos personales: no hay configuración
  ni código correspondiente.

<a id="s4"></a>

## 4. Arquitectura con diagrama Mermaid y flujo principal

```mermaid
flowchart LR
    U[[Navegador del usuario]] -->|GET /| W[Servidor de desarrollo Werkzeug]
    W --> A[Aplicación Flask · create_app]
    A --> C[Configuración · get_config / Config]
    A --> B[Blueprint main]
    B --> V[home.index]
    V --> T[Jinja2 · base.html + index.html]
    T --> R[Respuesta HTML]
    A --> S[Archivos estáticos · css/js/images]
```

**Flujo principal (petición `GET /`)**

```mermaid
sequenceDiagram
    participant U as Navegador
    participant W as Werkzeug (WSGI)
    participant A as Flask (create_app)
    participant B as Blueprint main
    participant T as Jinja2
    U->>W: GET /
    W->>A: WSGI environ
    A->>B: despacho a main.index
    B->>T: render_template("index.html", titulo=...)
    T-->>B: HTML
    B-->>A: Response
    A-->>W: Response
    W-->>U: 200 OK (HTML)
```

| Componente | Responsabilidad | Evidencia |
| --- | --- | --- |
| `run.py` | Punto de entrada local; crea la app y fija host/puerto | `run.py:10,13` |
| `app/__init__.py` | Fábrica `create_app`, carga de configuración y registro de blueprints | `app/__init__.py:10,22,28` |
| `app/config.py` | Clases de configuración y selección por `FLASK_ENV` | `app/config.py:8,17,23,30,43-54` |
| `app/routes/__init__.py` | Define y exporta el blueprint `main` | `app/routes/__init__.py:5-9` |
| `app/routes/home.py` | Implementa la ruta `/` | `app/routes/home.py:8-11` |
| `app/templates/` | Plantillas base y de inicio con bloques Jinja2 | `app/templates/base.html:1-27`, `index.html:1-11` |
| `app/static/` | CSS, JavaScript e imágenes | `app/static/css/style.css`, `app/static/js/main.js` |
| `tests/` | Fixtures y pruebas de humo | `tests/conftest.py:11-22`, `tests/test_home.py:4-16` |

<a id="s5"></a>

## 5. Estructura real del repositorio

```text
C:\Users\Estudiante\Documents\plantilla webapp\
├── app/
│   ├── __init__.py              # create_app(): fábrica y registro de blueprints
│   ├── config.py                # configuración por entorno desde variables de entorno
│   ├── routes/
│   │   ├── __init__.py          # exporta el blueprint principal
│   │   └── home.py              # ruta de inicio
│   ├── templates/
│   │   ├── base.html            # plantilla base con bloques Jinja2
│   │   └── index.html           # página de inicio
│   └── static/
│       ├── css/style.css        # estilos base
│       ├── js/main.js           # punto de entrada de JavaScript
│       └── images/.gitkeep      # marcador de directorio de imágenes
├── tests/
│   ├── conftest.py              # fixtures compartidas (cliente de pruebas)
│   └── test_home.py             # pruebas de humo de la ruta principal
├── docs/
│   ├── comandos.md              # recetario de comandos
│   ├── documentacion-tecnica.md # este documento
│   ├── plantilla-documentacion-tecnica.md # formato estándar reutilizable
│   └── examples/ejercicios.md   # ejercicios de consola
├── .env.example                 # variables de ejemplo, sin secretos reales
├── .gitignore                   # secretos, bytecode, entornos y cachés
├── pyproject.toml               # dependencias, extras de desarrollo y herramientas
├── README.md                    # documentación técnica e índices
├── requirements.txt             # dependencias de ejecución
└── run.py                       # entrada para ejecución local
```

Artefactos generados excluidos del árbol: `.venv/`, `__pycache__/`,
`.pytest_cache/` y `plantilla_webapp.egg-info/`. Evidencia: salida de
`Get-ChildItem -Force -Recurse -File` y reglas de `.gitignore`.

| Ruta | Tipo | Función | Evidencia |
| --- | --- | --- | --- |
| `app/__init__.py` | Archivo | Fábrica de la aplicación | `app/__init__.py:10` |
| `app/config.py` | Archivo | Configuración y selección de entorno | `app/config.py:8-54` |
| `app/routes/` | Directorio | Definición de rutas | `app/routes/__init__.py:5`, `home.py:8` |
| `app/templates/` | Directorio | Vistas Jinja2 | `index.html:1` (`{% extends "base.html" %}`) |
| `app/static/` | Directorio | Recursos servidos por Flask | Ruta `/static/<path:filename>` en `url_map` |
| `tests/` | Directorio | Pruebas automatizadas | `tests/conftest.py:11`, `tests/test_home.py:4` |
| `docs/` | Directorio | Documentación y plantilla estándar | Archivos listados en el árbol |
| `run.py` | Archivo | Arranque local | `run.py:10,13` |
| `pyproject.toml` | Archivo | Metadatos, dependencias y herramientas | `[project]`, `[project.optional-dependencies]`, `[tool.pytest.ini_options]` |
| `requirements.txt` | Archivo | Dependencia mínima de ejecución | `requirements.txt:1` |

<a id="s6"></a>

## 6. Tecnologías, lenguajes, frameworks y dependencias con su función

| Tecnología | Versión observada | Función en el proyecto | Evidencia |
| --- | --- | --- | --- |
| Python | `3.14.5` | Lenguaje base e intérprete del entorno | `sys.version.split()[0]` |
| pip | `26.3` | Instalación de dependencias en `.venv` | `.venv\Scripts\python.exe -m pip --version` |
| Flask | `3.1.3` | Framework web: aplicación, rutas, plantillas y estáticos | `requirements.txt:1`, `pyproject.toml` `dependencies`, `pip show Flask` |
| Werkzeug | `3.1.9` | Capa WSGI y servidor de desarrollo | `importlib.metadata.version("werkzeug")` |
| Jinja2 | `3.1.6` | Motor de plantillas | `importlib.metadata.version("jinja2")`, `render_template` en `home.py:11` |
| Click | `8.5.1` | Base del CLI de Flask | `importlib.metadata.version("click")` |
| pytest | `9.2.0` | Ejecución de pruebas y fixtures | `[project.optional-dependencies] dev`, `[tool.pytest.ini_options]` |
| Ruff | `0.17.6` | Lint y formateo | `[project.optional-dependencies] dev`, `ruff --version` |
| setuptools | `>=68` (requisito de build) | Backend de construcción e instalación editable | `pyproject.toml` `[build-system]` |

Transitivas de Flask declaradas por el propio paquete: `blinker`,
`itsdangerous`, `markupsafe`. Evidencia: salida de `pip show Flask` →
`Requires: blinker, click, itsdangerous, jinja2, markupsafe, werkzeug`.

<a id="s7"></a>

## 7. Bases de datos, integraciones y configuración por entorno, sin credenciales

**Bases de datos.** No hay base de datos. Evidencia: `requirements.txt:1` solo
declara Flask; no existen módulos de ORM, cliente SQL ni archivos de migración
en el árbol de `app/`.

**Integraciones externas.** Ninguna. Evidencia: no hay clientes HTTP, SDKs ni
variables de integración en el código; la única dependencia declarada es Flask.

| Variable de entorno | Propósito | Valor por defecto | Entornos | Evidencia |
| --- | --- | --- | --- | --- |
| `FLASK_APP` | Indica el módulo de entrada al CLI de Flask | `run.py` (en el archivo de ejemplo) | Desarrollo | `.env.example:2`, `docs/comandos.md` |
| `FLASK_ENV` | Selecciona la clase de configuración | `default` → `DevelopmentConfig` | Todos | `app/config.py:43-54`, `.env.example:3` |
| `FLASK_DEBUG` | Activa el modo depuración en la configuración base | `0` → `False` | Desarrollo | `app/config.py:12` |
| `SECRET_KEY` | Clave de firma de sesiones; obligatoria en producción | Marcador inseguro solo para desarrollo | Todos | `app/config.py:11,35-40`, `.env.example:5` |
| `PORT` | Puerto de escucha del servidor local | `5000` | Desarrollo | `run.py:13`, `.env.example:6` |

Política de secretos: `.env.example` contiene únicamente marcadores y
`.gitignore` excluye `.env` y conserva `!.env.example`. Evidencia: `.env.example:1`,
`.gitignore`; `Test-Path .env` → `False` (no hay archivo de secretos real en el
repositorio). En producción, `ProductionConfig.SECRET_KEY` lanza
`RuntimeError: SECRET_KEY debe definirse en producción` si la variable falta;
evidencia: ejecución controlada con `os.environ.pop('SECRET_KEY')` sobre una
instancia de `ProductionConfig`.

<a id="s8"></a>

## 8. Instalación, ejecución, pruebas y despliegue

```powershell
# 1. Entorno virtual e instalación (Python >= 3.10)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e ".[dev]"

# 2. Configuración local (sin credenciales reales)
copy .env.example .env

# 3. Ejecución local
python run.py
# o bien: flask --app run run --debug

# 4. Pruebas
python -m pytest
python -m pytest -v

# 5. Calidad
python -m ruff check .
python -m ruff format --check .
```

Evidencia de los comandos: `docs/comandos.md`; `pyproject.toml`
(`requires-python = ">=3.10"`, extras `dev`); `run.py:13`; resultado real de
`.\.venv\Scripts\python.exe -m pytest -q` → `3 passed in 0.18s`.

**Despliegue.** No hay configuración de despliegue en el repositorio: no existe
`Dockerfile`, `Procfile`, workflow de CI ni servidor WSGI de producción en las
dependencias (`requirements.txt:1`). Para producción se recomienda publicar la
fábrica `create_app()` mediante un servidor WSGI (por ejemplo, Gunicorn o
Waitress), definir `FLASK_ENV=production` y `SECRET_KEY` en el entorno, y
desactivar `DEBUG` (`app/config.py:30-40`). Evidencia de la fábrica:
`app/__init__.py:10-28`, `run.py:10`.

<a id="s9"></a>

## 9. API/endpoints y comportamiento funcional relevante

| Método | Ruta | Entrada | Salida | Estado | Evidencia |
| --- | --- | --- | --- | --- | --- |
| `GET` (también `HEAD`, `OPTIONS`) | `/` | Ninguna | HTML con título `Plantilla WebApp` | `200` | `app/routes/home.py:8-11`, `tests/test_home.py:4-7,9-12` |
| `GET` (también `HEAD`, `OPTIONS`) | `/static/<path:filename>` | Ruta de archivo estático | Contenido de CSS/JS/imagen | `200` / `404` | Mapa de rutas de Flask: `('static', 'GET,HEAD,OPTIONS', '/static/<path:filename>')` |
| `GET` | Cualquier otra ruta | Ninguna | Respuesta 404 de Flask | `404` | `tests/test_home.py:14-16` |

**Comportamiento relevante**

- La plantilla `index.html` extiende `base.html` y recibe la variable `titulo`
  desde la vista; evidencia: `app/templates/index.html:1`, `home.py:11`.
- La navegación usa `url_for('main.index')` y los recursos estáticos se
  resuelven con `url_for('static', ...)`; evidencia: `app/templates/base.html`.
- El cliente de pruebas confirma el código `200`, la presencia del título en el
  cuerpo HTML y el `404` para rutas desconocidas; evidencia:
  `tests/test_home.py:4-16`.
- No hay endpoints JSON, parámetros de consulta ni payloads; evidencia: único
  endpoint de aplicación `main.index` en `url_map`.

Evidencia del mapa de rutas (salida real):
`['/static/<path:filename>', '/']` y
`[('static', 'GET,HEAD,OPTIONS', '/static/<path:filename>'), ('main.index', 'GET,HEAD,OPTIONS', '/')]`.

<a id="s10"></a>

## 10. Operación, seguridad, privacidad, respaldo y recuperación

- **Operación.** El servidor local escucha en `0.0.0.0` en el puerto de `PORT`
  (por defecto `5000`); evidencia: `run.py:13`. No hay configuración de logging
  personalizada: se usa la salida estándar del servidor de desarrollo de Flask;
  evidencia: ausencia de módulos `logging` en `app/`. Como comprobación operativa
  mínima puede usarse `GET /` (responde `200`, ver `tests/test_home.py:4-7`).
- **Seguridad.** `ProductionConfig` exige `SECRET_KEY` y lanza `RuntimeError`
  cuando falta (`app/config.py:35-40`, verificación controlada); `DEBUG` es
  `True` en desarrollo y pruebas (`app/config.py:20,27`) y `False` en producción
  (`app/config.py:33`). `.env` está excluido por `.gitignore` y no existe en el
  árbol (`Test-Path .env` → `False`). No hay autenticación, autorización ni
  protección CSRF porque no hay formularios ni endpoints de escritura
  (`app/routes/` contiene solo `home.py`).
- **Privacidad.** La aplicación no recoge, almacena ni transmite datos
  personales: no hay base de datos, formularios, analítica ni integraciones
  externas (evidencia: secciones 3 y 7).
- **Respaldo.** No hay datos persistentes que respaldar; el activo a conservar
  es el código fuente y `.env.example`. Actualmente no repositorio Git local
  (`Test-Path .git` → `False`), por lo que se recomienda inicializarlo y
  publicar un remoto antes de considerar el respaldo completado.
- **Recuperación.** Recrear `.venv`, instalar desde `requirements.txt` y el
  extra `dev`, copiar `.env.example` a `.env`, ejecutar `pytest` y arrancar con
  `python run.py`. Evidencia: `docs/comandos.md`, sección 8 de este documento.

<a id="s11"></a>

## 11. Soporte técnico y procedimiento de reporte

**Canal actual.** No configurado: no hay repositorio Git local (`Test-Path .git`
→ `False`), remoto, sistema de incidencias ni correo de soporte documentado.
Evidencia: listado de archivos y salida de `Test-Path .git`.

**Procedimiento propuesto al habilitar el canal oficial**

1. Confirmar la versión del documento (`1.0.0`) y del proyecto
   (`plantilla-webapp 0.1.0`): sección 1 y `pyproject.toml`.
2. Reproducir el fallo y capturar el comando exacto, la salida completa, el
   sistema operativo (`Windows-10-10.0.19045-SP0`) y la versión de Python
   (`3.14.5`).
3. Registrar el hallazgo en el canal que se defina (issue del repositorio o
   helpdesk del equipo), indicando componente afectado y pasos de reproducción.
4. Adjuntar evidencia sin incluir credenciales, tokens ni datos personales;
   usar solo `.env.example` como referencia de variables.
5. El responsable clasifica la incidencia, registra prioridad, comunica el
   avance y cierra con la versión del documento que incorpora la corrección.

Plantilla mínima de reporte: `componente`, `comando`, `salida`, `entorno`,
`resultado esperado`, `resultado observado`, `evidencia adjunta`.

<a id="s12"></a>

## 12. Versión, fecha de actualización e historial de cambios

| Versión | Fecha | Cambio | Autor/equipo | Evidencia |
| --- | --- | --- | --- | --- |
| `1.0.0` | `2026-12-03` | Versión inicial: documento generado con el formato estándar de 12 secciones, con evidencias de código y entorno e índices enlazados desde `README.md` | Equipo de desarrollo | `docs/plantilla-documentacion-tecnica.md`, este archivo |
