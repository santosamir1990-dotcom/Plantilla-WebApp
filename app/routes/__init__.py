"""Blueprints de la aplicación."""

from flask import Blueprint

main_bp = Blueprint("main", __name__)

# Importar después de crear ``main_bp`` para registrar las rutas en él.
from app.routes import home  # noqa: F401

__all__ = ["main_bp"]
