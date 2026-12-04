"""Rutas públicas principales del sitio."""

from flask import render_template

from app.routes import main_bp


@main_bp.get("/")
def index() -> str:
    """Renderiza la página de inicio."""
    return render_template("index.html", titulo="Plantilla WebApp")
