<div align="center">

![MapPipe Banner](docs/banner.svg)

<br>

[![CI](https://github.com/reyesluis4-png/MapPipe/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/reyesluis4-png/MapPipe/actions)
[![Codecov](https://codecov.io/gh/reyesluis4-png/MapPipe/branch/main/graph/badge.svg)](https://codecov.io/gh/reyesluis4-png/MapPipe)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue?logo=python)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Version](https://img.shields.io/badge/version-2.1.0-blue)](https://github.com/reyesluis4-png/MapPipe/releases)
[![Docker](https://img.shields.io/badge/docker-ready-2496ED?logo=docker)](docker-compose.yml)
[![Contributors](https://img.shields.io/github/contributors/reyesluis4-png/MapPipe)](https://github.com/reyesluis4-png/MapPipe/graphs/contributors)

[🚀 Demo](https://reyesluis4-png.github.io/MapPipe) · [📖 Docs](docs/) · [🤝 Contribuir](CONTRIBUTING.md) · [🐛 Issues](https://github.com/reyesluis4-png/MapPipe/issues)

</div>

---

## 📋 Tabla de contenidos

- [Características](#-características)
- [Arquitectura](#-arquitectura)
- [Instalación](#-instalación)
- [Uso rápido](#-uso-rápido)
- [Transformadores](#-transformadores)
- [Docker](#-docker)
- [Desarrollo](#-desarrollo)
- [Roadmap](#-roadmap)
- [Contribuir](#-contribuir)
- [Licencia](#-licencia)

---

## ✨ Características

- 🎨 **Canvas visual** drag-and-drop para diseñar pipelines sin código
- 🛰️ **15 transformadores raster** listos: lectura, escritura, reproyección, NDVI, hillshade, contornos, VRT, etc.
- 🗺️ **Previsualización cartográfica** con MapLibre GL
- ⚡ **API REST** con FastAPI + OpenAPI auto-generado
- 🔌 **Conector Smallworld/TICS** para redes eléctricas (próximamente)
- 🐳 **Docker + Compose** para despliegue en minutos
- 🔧 **Sistema de plugins** para extender con transformadores de terceros
- 🧪 **Tests unitarios** con pytest + cobertura (Codecov)
- 🚀 **Releases automáticos** con notas basadas en Conventional Commits

---

## 🏗️ Arquitectura

```
┌─────────────┐      ┌─────────────┐      ┌─────────────┐
│   Frontend  │◄────►│   Backend   │◄────►│   PostGIS   │
│  (Vanilla)  │      │  (FastAPI)  │      │   Redis     │
└─────────────┘      └─────────────┘      └─────────────┘
       │                    │
       ▼                    ▼
┌─────────────┐      ┌─────────────┐
│ MapLibre GL │      │   Celery    │
│   Preview   │      │   Workers   │
└─────────────┘      └─────────────┘
```

Más detalles en [docs/architecture.md](docs/architecture.md).

---

## 🚀 Instalación

### Local (desarrollo)

```bash
git clone https://github.com/reyesluis4-png/MapPipe.git
cd MapPipe
pip install -e ".[dev,geospatial]"
```

### Docker (producción)

```bash
docker-compose up -d
```

---

## ▶️ Uso rápido

### 1. Iniciar servidor

```bash
# Modo desarrollo (debug activo)
MAPPIPE_DEBUG=true python run.py

# Modo producción
python run.py
```

La API estará en `http://localhost:5000`.

### 2. Abrir interfaz

Abre `web/index.html` en tu navegador o visita `http://localhost:5000`.

### 3. Crear pipeline por API

```bash
curl -X POST http://localhost:5000/api/v1/pipelines \
  -H "Content-Type: application/json" \
  -d '{
    "name": "ndvi_pipeline",
    "nodes": [
      {"id": "read", "transformer": "Read GeoTIFF", "params": {"path": "/data/sentinel.tif"}},
      {"id": "calc", "transformer": "Calculator", "params": {"expression": "(B4 - B3) / (B4 + B3)"}},
      {"id": "write", "transformer": "Write GeoTIFF", "params": {"path": "/data/ndvi.tif"}}
    ],
    "edges": [
      {"from": "read", "to": "calc"},
      {"from": "calc", "to": "write"}
    ]
  }'
```

Más ejemplos en [examples/](examples/).

---

## 🔧 Transformadores

### Raster (15 implementados)

| Transformador | Tipo | Descripción |
|---------------|------|-------------|
| Read GeoTIFF | Reader | Lee archivos `.tif` |
| Write GeoTIFF | Writer | Escribe archivos `.tif` con compresión LZW/DEFLATE |
| Reproject | Processor | Cambia CRS con remuestreo configurable |
| Clip | Processor | Recorta por geometría o bounds |
| Merge | Processor | Fusiona múltiples rasters |
| Calculator | Processor | Operaciones aritméticas entre bandas (`B1 + B2`) |
| Band Selector | Processor | Selecciona subconjunto de bandas |
| Contour | Processor | Líneas de contorno (GDAL) |
| Hillshade | Processor | Sombreado de relieve con azimut/altitud |
| NDVI | Processor | Índice de vegetación (bandas roja + NIR) |
| Warp | Processor | Transformación de malla (gdalwarp) |
| Translate | Processor | Conversión de formato (gdaltranslate) |
| Build VRT | Processor | Construye raster virtual |
| Resample | Processor | Cambia resolución con método configurable |
| Stats | Processor | Estadísticas por banda + percentiles |

### Vector (próximamente)
Shapefile, Buffer, Intersect, Union, Dissolve, Spatial Join.

### Smallworld (próximamente)
Conector TICS/VMDS para redes eléctricas.

---

## 🐳 Docker

```bash
# Levantar todo (API + PostGIS + Redis + Worker)
docker-compose up -d

# Ver logs
docker-compose logs -f api

# Ejecutar tests en contenedor
docker-compose exec api pytest tests/ -v

# Escalar workers
docker-compose up -d --scale worker=4
```

---

## 🛠️ Desarrollo

```bash
# Instalar en modo editable con todas las dependencias
pip install -e ".[dev,geospatial,database,async]"

# Ejecutar tests
pytest tests/ -v --cov=mappipe --cov-report=html

# Lint (si instalas pre-commit)
pre-commit run --all-files

# Formatear código
black mappipe/ tests/
isort mappipe/ tests/
```

Ver [docs/development.md](docs/development.md) para más detalles.

---

## 🗺️ Roadmap

- [x] 15 transformadores raster
- [x] Canvas visual drag-and-drop
- [x] API REST con FastAPI
- [x] Docker + Compose
- [x] Tests unitarios + Codecov
- [x] Releases automáticos
- [ ] Transformadores vectoriales (Q3 2026)
- [ ] Conector Smallworld/TICS (Q3 2026)
- [ ] Previsualización raster en canvas (MapLibre)
- [ ] Ejecución distribuida con Celery + Redis
- [ ] Plugin marketplace
- [ ] Soporte para datos LiDAR (LAS/LAZ)

---

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Lee [CONTRIBUTING.md](CONTRIBUTING.md) para guías de código, commits y PRs.

1. Fork el repositorio
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`
3. Commitea con [Conventional Commits](https://www.conventionalcommits.org/)
4. Abre un PR hacia `develop`

---

## 📄 Licencia

[MIT](LICENSE) © 2026 MapPipe Contributors

---

<div align="center">

⭐ **Si te es útil, dale una estrella en GitHub** ⭐

</div>
