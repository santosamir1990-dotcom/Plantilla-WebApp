# Recetario de comandos

## Entorno virtual

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

En macOS/Linux: `source .venv/bin/activate`.

## Instalación

```powershell
pip install -r requirements.txt
pip install -e ".[dev]"   # incluye pytest y herramientas de desarrollo
```

## Ejecución local

```powershell
copy .env.example .env     # ajusta los valores antes de usar
python run.py
```

También es posible usar el CLI de Flask:

```powershell
$env:FLASK_APP = "run.py"
flask run --debug
```

## Pruebas

```powershell
pytest
pytest -v
pytest tests/test_home.py
```

## Calidad de código

```powershell
ruff check .
ruff format --check .
```
