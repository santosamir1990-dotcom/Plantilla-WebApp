# Ejercicios de consola conservados como referencia

Comandos útiles para explorar la aplicación desde la consola interactiva.

```powershell
python
```

```python
>>> from app import create_app
>>> app = create_app()
>>> app.url_map
<Rule '/' (GET, HEAD, OPTIONS) -> main.index>
>>> client = app.test_client()
>>> client.get('/').status_code
200
```

## Ver la configuración activa

```python
>>> from app.config import get_config
>>> get_config().DEBUG
True
>>> get_config('production').__name__
'ProductionConfig'
```

## Renderizar una plantilla sin servidor

```python
>>> with app.app_context():
...     from flask import render_template
...     html = render_template('index.html', titulo='Prueba')
>>> 'Prueba' in html
True
```
