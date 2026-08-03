# Changelog — MapPipe

Todos los cambios notables de este proyecto se documentarán en este archivo.

El formato sigue [Keep a Changelog](https://keepachangelog.com/es/1.0.0/)
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

---

## [2.1.0] — 2026-08-01

### 🔒 Seguridad
- Reemplazado `eval()` inseguro en `RasterCalculator` por `_safe_eval()` basado en `ast` (FIX-06)

### 🐛 Correcciones
- Corregido `NameError` en `tests/test_raster.py` (FIX-01)
- CI dispara en PR hacia `develop` (FIX-02)
- UI bloquea transformadores no implementados (Vector/Smallworld) con indicador "Próximamente" (FIX-03)
- Añadido `import os` faltante en `transforms.py` (FIX-04)
- Entry point `mappipe` extraído a función `main()` con debug configurable (FIX-05)
- Conteo de transformadores alineado a 15 en documentación (FIX-07)
- Flask debug configurable vía `MAPPIPE_DEBUG` en `server.py` (FIX-08)
- Eliminada referencia rota a imagen en README (FIX-09)
- `pytest` movido a dependencias de desarrollo (FIX-10)
- `BandSelector` usa `dataclasses.replace` para evitar mutación in-place (FIX-11)

### ✨ Nuevas funcionalidades
- Canvas visual con drag-and-drop de nodos
- Menú contextual (clic derecho): conectar, desconectar, eliminar nodos y conexiones
- Panel de propiedades dinámico por transformador (campos tipados: número, select, checkbox, archivo)
- Selector de archivo integrado para Readers y Writers
- Toasts en lugar de alerts para notificaciones
- Grafo de conocimiento interactivo (HTML)

### 🏗️ Infraestructura
- Docker + docker-compose con PostGIS, Redis y Celery workers
- `pyproject.toml` con extras `[dev]`, `[geospatial]`, `[database]`, `[async]`
- Sistema de plugins con entry points
- Tests con fixtures reutilizables (`conftest.py`)

---

## [2.0.0] — 2026-07-15

### ✨ Nuevas funcionalidades
- API REST con FastAPI
- 13 transformadores raster iniciales
- Interfaz web básica

---

## [1.0.0] — 2026-06-01

### ✨ Nuevas funcionalidades
- Prototipo inicial con motor de pipelines
- Soporte básico para GeoTIFF
