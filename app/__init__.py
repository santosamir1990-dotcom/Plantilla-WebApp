"""Fábrica de aplicaciones Flask para la plantilla WebApp."""

from __future__ import annotations

from flask import Flask

from app.config import get_config


def create_app(config_object: object | str | None = None) -> Flask:
    """Crea y configura una instancia de la aplicación Flask.

    Args:
        config_object: Clase, ruta de importación o ``None``. Si es ``None``
            se usa la configuración indicada por ``FLASK_ENV``.

    Returns:
        La aplicación configurada con todos sus blueprints registrados.
    """
    app = Flask(__name__, instance_relative_config=True)

    app.config.from_object(config_object or get_config())
    # La carpeta ``instance/`` permite sobreescribir la configuración en local.
    app.config.from_pyfile("config.py", silent=True)

    from app.routes import main_bp

    app.register_blueprint(main_bp)

    return app
