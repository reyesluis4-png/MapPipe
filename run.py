#!/usr/bin/env python3
"""MapPipe v2.1 — Entry point principal."""

import os
from mappipe.api.server import create_app


def main():
    app = create_app()
    print("=" * 60)
    print("🗺️  MapPipe v2.1 - ETL Espacial Open Source")
    print("=" * 60)
    print("Servidor API: http://localhost:5000")
    print("Interfaz:    Abre web/index.html en tu navegador")
    print("=" * 60)
    debug = os.environ.get("MAPPIPE_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=5000, debug=debug)


if __name__ == '__main__':
    main()
