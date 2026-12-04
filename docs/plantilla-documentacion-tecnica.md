# Plantilla estándar de documentación técnica

> **Instrucciones de uso.** Copia este archivo como `docs/documentacion-tecnica.md`
> en cada proyecto y sustituye los marcadores `[...]`. Conserva el orden de las
> 12 secciones numeradas y sus títulos. Si un apartado no aplica, escribe
> `No aplica` y explica el motivo; no lo elimines. Cada dato debe llevar una
> **evidencia verificable**: `ruta/archivo.py:L12`, un comando ejecutado con su
> salida, un archivo de configuración o una salida del entorno. Nunca registres
> credenciales, tokens, claves reales ni datos personales: documenta solo el
> nombre de la variable, su propósito y su valor por defecto.
>
> Índice: [1](#s1) · [2](#s2) · [3](#s3) · [4](#s4) · [5](#s5) · [6](#s6) ·
> [7](#s7) · [8](#s8) · [9](#s9) · [10](#s10) · [11](#s11) · [12](#s12)

<a id="s1"></a>

## 1. Identificación del documento y datos del proyecto

| Campo | Valor | Evidencia |
| --- | --- | --- |
| Código del documento | `[DOC-TEC-XXX]` | `[Convención de nomenclatura del equipo]` |
| Título | `[Nombre del sistema] — documentación técnica` | `[Este archivo]` |
| Versión | `[x.y.z]` | `[Historial, sección 12]` |
| Fecha de actualización | `[AAAA-MM-DD]` | `[Historial, sección 12]` |
| Estado | `[Borrador / Vigente / Obsoleto]` | `[Control de cambios del repositorio]` |
| Responsable | `[Equipo o rol, sin datos personales]` | `[Política de propiedad del proyecto]` |
| Proyecto | `[Nombre del sistema]` | `[pyproject.toml / package.json / manifiesto]` |
| Ruta raíz | `[Ruta lógica del repositorio]` | `[Salida de Get-Location / pwd]` |
| Repositorio / control de versiones | `[URL o "sin VCS"]` | `[Salida de git remote -v / Test-Path .git]` |
| Sistema operativo de referencia | `[SO y versión]` | `[Salida de platform.platform() / ver]` |

<a id="s2"></a>

## 2. Resumen ejecutivo

`[Párrafo de 3 a 5 líneas: qué es el sistema, problema que resuelve, usuarios
principales, tecnología central y estado actual. Cada afirmación clave debe
poder rastrearse a las secciones posteriores.]`

Evidencia: `[ruta al código o comando que respalda el resumen]`.

<a id="s3"></a>

## 3. Función principal, alcance y exclusiones

**Función principal.** `[Describe la capacidad central del sistema en una
oración.]`

**Alcance incluido**

- `[Capacidad 1 — evidencia: ruta:línea]`
- `[Capacidad 2 — evidencia: ruta:línea]`

**Exclusiones (fuera de alcance)**

- `[Exclusión 1 — motivación y evidencia de que no está implementado]`
- `[Exclusión 2 — motivación y evidencia de que no está implementado]`

Evidencia: `[archivos, dependencias ausentes, pruebas]`.

<a id="s4"></a>

## 4. Arquitectura con diagrama Mermaid y flujo principal

```mermaid
flowchart LR
    U[[Usuario]] --> C[Cliente / navegador]
    C --> S[[Servidor de aplicación]]
    S --> A[Componente principal]
    A --> V[Capa de presentación]
    A --> D[(Persistencia, si aplica)]
    V --> R[Respuesta]
```

**Flujo principal (secuencia)**

```mermaid
sequenceDiagram
    participant U as Usuario
    participant C as Cliente
    participant A as Aplicación
    participant P as Presentación
    U->>C: [Acción del usuario]
    C->>A: [Petición]
    A->>P: [Procesamiento / renderizado]
    P-->>A: [Resultado]
    A-->>C: [Respuesta]
    C-->>U: [Visualización]
```

**Componentes**

| Componente | Responsabilidad | Evidencia |
| --- | --- | --- |
| `[Nombre]` | `[Función]` | `[ruta:línea]` |

<a id="s5"></a>

## 5. Estructura real del repositorio

```text
[Raíz del proyecto]/
├── [directorio]/            # [función]
│   └── [archivo]            # [función]
└── [archivo]                # [función]
```

> Copia el árbol desde una salida real, excluyendo artefactos generados
> (`.venv`, `__pycache__`, cachés). Evidencia: `[comando usado para listar]`.

| Ruta | Tipo | Función | Evidencia |
| --- | --- | --- | --- |
| `[ruta]` | `[archivo/directorio]` | `[función]` | `[ruta:línea]` |

<a id="s6"></a>

## 6. Tecnologías, lenguajes, frameworks y dependencias con su función

| Tecnología | Versión observada | Función en el proyecto | Evidencia |
| --- | --- | --- | --- |
| `[Lenguaje]` | `[versión]` | `[función]` | `[comando -V / manifiesto]` |
| `[Framework]` | `[versión]` | `[función]` | `[requirements.txt / pyproject.toml]` |
| `[Dependencia]` | `[versión]` | `[función]` | `[import en código]` |
| `[Herramienta de prueba]` | `[versión]` | `[función]` | `[archivo de configuración]` |

Evidencia: `[salida de pip list / importlib.metadata / manifiesto]`.

<a id="s7"></a>

## 7. Bases de datos, integraciones y configuración por entorno, sin credenciales

**Bases de datos.** `[Tipo o "No hay base de datos"]`. Evidencia:
`[ausencia de dependencias y de código de acceso a datos]`.

**Integraciones externas.** `[Servicios consumidos o "Ninguna"]`. Evidencia:
`[código de cliente HTTP / variables de entorno]`.

| Variable de entorno | Propósito | Valor por defecto | Entornos | Evidencia |
| --- | --- | --- | --- | --- |
| `[NOMBRE_VAR]` | `[para qué sirve]` | `[seguro, no sensible]` | `[dev/test/prod]` | `[config.py:Lx, .env.example]` |

> No documentar valores reales de `SECRET_KEY`, tokens ni credenciales.
> Evidencia de la política: `[.gitignore, .env.example]`.

<a id="s8"></a>

## 8. Instalación, ejecución, pruebas y despliegue

```powershell
# Instalación
[comando de creación de entorno + instalación]

# Ejecución local
[comando de arranque]

# Pruebas
[comando de pruebas]

# Calidad
[comando de lint/format]
```

**Despliegue.** `[Estado real: "no configurado" o descripción del proceso]`.
Evidencia: `[presencia/ausencia de Dockerfile, Procfile, pipeline, servidor WSGI]`.

<a id="s9"></a>

## 9. API/endpoints y comportamiento funcional relevante

| Método | Ruta | Entrada | Salida | Código/estado | Evidencia |
| --- | --- | --- | --- | --- | --- |
| `[GET]` | `[/]` | `[ninguna / parámetros]` | `[HTML/JSON]` | `[200]` | `[ruta:línea, prueba]` |

**Comportamiento relevante**

- `[Validación, manejo de errores, cabeceras, etc. — evidencia: ruta:línea]`

Evidencia: `[salida del mapa de rutas y de las pruebas]`.

<a id="s10"></a>

## 10. Operación, seguridad, privacidad, respaldo y recuperación

- **Operación:** `[logs, healthcheck, monitorización — evidencia]`.
- **Seguridad:** `[gestión de secretos, DEBUG, cabeceras, permisos — evidencia]`.
- **Privacidad:** `[datos tratados o "no se recogen datos personales" — evidencia]`.
- **Respaldo:** `[qué se respalda y cómo, o "no aplica" — evidencia]`.
- **Recuperación:** `[pasos para restaurar el servicio — evidencia]`.

<a id="s11"></a>

## 11. Soporte técnico y procedimiento de reporte

1. Verificar la versión del documento y del sistema (secciones 1 y 12).
2. Reproducir el problema y capturar comandos, salida y entorno.
3. Registrar el hallazgo en `[canal oficial: issue, helpdesk, correo del equipo]`.
4. Adjuntar evidencia sin incluir credenciales ni datos personales.
5. El responsable clasifica, prioriza y comunica la resolución.

Evidencia del canal: `[configuración del repositorio o política de soporte]`.

<a id="s12"></a>

## 12. Versión, fecha de actualización e historial de cambios

| Versión | Fecha | Cambio | Autor/equipo | Evidencia |
| --- | --- | --- | --- | --- |
| `[x.y.z]` | `[AAAA-MM-DD]` | `[descripción]` | `[rol]` | `[commit / este archivo]` |
