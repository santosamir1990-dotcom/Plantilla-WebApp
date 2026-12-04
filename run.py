"""Punto de entrada para ejecutar la aplicación en local."""

from __future__ import annotations

import os

from app import create_app
from app.config import get_config

app = create_app(get_config())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
