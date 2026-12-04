"""Fixtures compartidas por la suite de pruebas."""

from __future__ import annotations

import pytest

from app import create_app
from app.config import TestingConfig


@pytest.fixture()
def app():
    """Aplicación configurada para pruebas."""
    application = create_app(TestingConfig)
    yield application


@pytest.fixture()
def client(app):
    """Cliente de pruebas HTTP de Flask."""
    return app.test_client()
