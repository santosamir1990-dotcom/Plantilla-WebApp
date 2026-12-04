"""Configuración de la aplicación cargada desde variables de entorno."""

from __future__ import annotations

import os


class Config:
    """Configuración base compartida por todos los entornos."""

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-cambiar")
    DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"
    TESTING = False
    TEMPLATES_AUTO_RELOAD = True


class DevelopmentConfig(Config):
    """Configuración para desarrollo local."""

    DEBUG = True


class TestingConfig(Config):
    """Configuración usada por la suite de pruebas."""

    TESTING = True
    DEBUG = True


class ProductionConfig(Config):
    """Configuración de producción: exige secretos reales."""

    DEBUG = False

    @property
    def SECRET_KEY(self) -> str:
        secret = os.getenv("SECRET_KEY")
        if not secret:
            raise RuntimeError("SECRET_KEY debe definirse en producción")
        return secret


config_by_name: dict[str, type[Config]] = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}


def get_config(name: str | None = None) -> type[Config]:
    """Devuelve la clase de configuración para ``name`` o ``FLASK_ENV``."""
    selected = (name or os.getenv("FLASK_ENV", "default")).lower()
    return config_by_name.get(selected, Config)
