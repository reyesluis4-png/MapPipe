<div align="center">

<<<<<<< HEAD
# 🔷 MapPipe

**Plataforma open source para diseño y ejecución de flujos de transformación de datos espaciales**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![MapLibre](https://img.shields.io/badge/MapLibre-GL-3965B1)](https://maplibre.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen.svg)](CONTRIBUTING.md)

[🚀 Demo en vivo](#demo) · [📖 Documentación](#documentación) · [🤝 Contribuir](#cómo-contribuir) · [📜 Roadmap](#roadmap)
=======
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
>>>>>>> 923915e (feat: release MapPipe v2.1.0)

</div>

---

<<<<<<< HEAD
## 🎯 Qué es MapPipe
## 🚀 Instalacion Rapida

```bash
git clone https://github.com/tuusuario/mappipe.git
cd mappipe

# Windows: doble clic en start.bat
# Linux/Mac: ./start.sh
```

Para instrucciones detalladas, ver [INSTALL.md](INSTALL.md).

---


MapPipe es una plataforma web para diseñar, ejecutar y monitorear **pipelines de transformación de datos geoespaciales** de forma visual. Es **open source, ligero y extensible**.

Ideal para:
- 🗺️ Ingenieros GIS que necesitan automatizar flujos de datos espaciales
- ⚡ Equipos de redes eléctricas que migran datos entre formatos (PostGIS, GeoJSON, Shapefile, CSV)
- 🏛️ Organismos públicos que requieren interoperabilidad cartográfica
- 👨‍💻 Desarrolladores que quieren extender transformadores personalizados
=======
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
>>>>>>> 923915e (feat: release MapPipe v2.1.0)

---

## ✨ Características

<<<<<<< HEAD
| Característica | Descripción |
|----------------|-------------|
| 🎨 **Editor Visual** | Arrastra y conecta nodos en canvas interactivo |
| 🗄️ **Multi-origen** | Lectores: PostGIS, GeoJSON, CSV, Shapefile |
| 🔧 **Transformaciones** | Buffer, reproyección CRS, filtros, uniones espaciales |
| 📤 **Exportación** | GeoJSON, Shapefile, CSV, PostGIS Writer |
| 🗺️ **Preview Cartográfico** | Mapa integrado con MapLibre GL para validar resultados |
| ⚡ **Ejecución en Tiempo Real** | Logs en vivo y monitoreo de cada etapa |
| 💾 **Persistencia** | SQLite embebido (sin PostgreSQL requerido) |
| 🔐 **Autenticación JWT** | Sistema de usuarios con tokens seguros |
| 🧩 **Extensible** | Arquitectura de plugins para transformadores personalizados |

---

## 🚀 Demo

### Opción 1: HTML Standalone (sin instalar nada)
Descarga `mappipe_standalone.html` y ábrelo directamente en tu navegador. Incluye 2 pipelines demo precargados.

### Opción 2: Backend Completo
```bash
git clone https://github.com/tuusuario/mappipe.git
cd mappipe
pip install -r requirements.txt
python main.py
# Abre http://localhost:8000
# Usuario demo: demo@demo.com / demo123
```

---

## 📦 Instalación

### Requisitos
- Python 3.10+
- pip

### Pasos
```bash
# 1. Clonar repositorio
git clone https://github.com/tuusuario/mappipe.git
cd mappipe

# 2. Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar
python main.py

# 5. Abrir navegador en http://localhost:8000
```
=======
- 🎨 **Canvas visual** drag-and-drop para diseñar pipelines sin código
- 🛰️ **15 transformadores raster** listos: lectura, escritura, reproyección, NDVI, hillshade, contornos, VRT, etc.
- 🗺️ **Previsualización cartográfica** con MapLibre GL
- ⚡ **API REST** con FastAPI + OpenAPI auto-generado
- 🔌 **Conector Smallworld/TICS** para redes eléctricas (próximamente)
- 🐳 **Docker + Compose** para despliegue en minutos
- 🔧 **Sistema de plugins** para extender con transformadores de terceros
- 🧪 **Tests unitarios** con pytest + cobertura (Codecov)
- 🚀 **Releases automáticos** con notas basadas en Conventional Commits
>>>>>>> 923915e (feat: release MapPipe v2.1.0)

---

## 🏗️ Arquitectura

```
<<<<<<< HEAD
┌─────────────────────────────────────────────────────────┐
│                      CLIENTE (Navegador)                 │
│  ┌─────────────┐  ┌──────────────┐  ┌─────────────────┐ │
│  │ Editor Vis. │  │ Mapa Preview │  │ Panel Ejecución │ │
│  │  (Canvas)   │  │ (MapLibre)   │  │   (Logs)        │ │
│  └─────────────┘  └──────────────┘  └─────────────────┘ │
└────────────────────┬────────────────────────────────────┘
                     │ HTTP / WebSocket
┌────────────────────▼────────────────────────────────────┐
│                   FASTAPI BACKEND                        │
│  ┌────────────┐ ┌─────────────┐ ┌─────────────────────┐ │
│  │   Auth     │ │  Pipeline   │ │   Ejecutor          │ │
│  │   (JWT)    │ │   Engine    │ │   (Async)           │ │
│  └────────────┘ └─────────────┘ └─────────────────────┘ │
│  ┌────────────┐ ┌─────────────┐ ┌─────────────────────┐ │
│  │  Readers   │ │ Transforms  │ │     Writers         │ │
│  │ (PostGIS,  │ │ (Buffer,    │ │ (GeoJSON,           │ │
│  │  CSV, etc) │ │  Reproject) │ │  SHP, CSV)          │ │
│  └────────────┘ └─────────────┘ └─────────────────────┘ │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              PERSISTENCIA (SQLite)                       │
│  ┌──────────┐  ┌───────────┐  ┌──────────────────┐     │
│  │  users   │  │ pipelines │  │   executions     │     │
│  └──────────┘  └───────────┘  └──────────────────┘     │
└─────────────────────────────────────────────────────────┘
=======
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
>>>>>>> 923915e (feat: release MapPipe v2.1.0)
```

---

<<<<<<< HEAD
## 🛠️ Uso Rápido

### 1. Crear un Pipeline
1. Arrastra componentes desde la barra lateral al canvas
2. Conecta nodos: selecciona uno, mantén `Shift` y haz clic en el destino
3. Edita propiedades haciendo clic en cada nodo

### 2. Ejecutar
1. Guarda el pipeline con el botón "Guardar"
2. Presiona "Ejecutar" para ver los logs en tiempo real

### 3. Ver en Mapa
1. Presiona el botón "Mapa" para abrir el preview cartográfico
2. Visualiza los datos de tu pipeline sobre el mapa base

---

## 🧩 Transformadores Disponibles

### Readers (Entrada)
| Transformador | Descripción | Parámetros |
|---------------|-------------|------------|
| `PostGIS Reader` | Lee desde base de datos PostgreSQL/PostGIS | `tabla`, `query` |
| `CSV Reader` | Lee archivo CSV con coordenadas | `ruta`, `columna_x`, `columna_y` |
| `GeoJSON Reader` | Lee archivo GeoJSON | `ruta` |

### Transforms (Procesamiento)
| Transformador | Descripción | Parámetros |
|---------------|-------------|------------|
| `Buffer` | Crea zona de influencia | `distancia` (metros) |
| `Reproject` | Cambia sistema de coordenadas | `target_crs` (ej: EPSG:4326) |
| `Filter` | Filtra por atributos o geometría | `condición` |

### Writers (Salida)
| Transformador | Descripción | Parámetros |
|---------------|-------------|------------|
| `GeoJSON Writer` | Exporta a GeoJSON | `ruta`, `formato` |
| `Shapefile Writer` | Exporta a SHP | `ruta` |
| `PostGIS Writer` | Escribe a base de datos | `tabla`, `conexión` |

---

## 📜 Roadmap

### ✅ Completado (v0.1)
- [x] Editor visual con canvas interactivo
- [x] Sistema de autenticación JWT
- [x] Persistencia SQLite
- [x] Preview cartográfico MapLibre GL
- [x] Ejecución simulada con logs

### 🚧 En Desarrollo (v0.2)
- [ ] Ejecución real de pipelines (no simulada)
- [ ] Conector GE Smallworld (TICS)
- [ ] Transformadores personalizables vía plugins
- [ ] Historial de ejecuciones con resultados descargables

### 🔮 Futuro (v1.0)
- [ ] Soporte PostgreSQL/PostGIS nativo
- [ ] Ejecución programada (cron jobs)
- [ ] API REST completa para integración
- [ ] Tests unitarios y de integración
- [ ] Despliegue con Docker Compose
- [ ] Panel de administración de usuarios

---

## 🤝 Cómo Contribuir

¡MapPipe es un proyecto comunitario y tu contribución es bienvenida!

### Pasos para contribuir
1. **Fork** el repositorio
2. Crea una **rama** para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Realiza tus cambios y **commitea** (`git commit -m 'Agrega nueva funcionalidad'`)
4. **Push** a tu fork (`git push origin feature/nueva-funcionalidad`)
5. Abre un **Pull Request**

### Áreas donde necesitamos ayuda
- 🧪 **Tests**: Cobertura de tests unitarios y de integración
- 🗺️ **Nuevos transformadores**: Conectores para más fuentes de datos (Oracle Spatial, FileGDB, KML)
- 🎨 **UI/UX**: Mejoras en la interfaz, temas, accesibilidad
- 📚 **Documentación**: Tutoriales, guías de usuario, traducciones
- 🔧 **DevOps**: Docker, CI/CD, despliegue en Kubernetes

Lee [CONTRIBUTING.md](CONTRIBUTING.md) para más detalles.

---

## 📁 Estructura del Proyecto

```
mappipe/
├── main.py                 # Backend FastAPI
├── requirements.txt        # Dependencias Python
├── LICENSE                 # Licencia MIT
├── README.md              # Este archivo
├── CONTRIBUTING.md        # Guía de contribución
├── .gitignore             # Archivos ignorados por Git
├── db/                    # Base de datos SQLite (auto-generada)
└── static/
    └── index.html         # Frontend SPA completo
=======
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
>>>>>>> 923915e (feat: release MapPipe v2.1.0)
```

---

<<<<<<< HEAD
## 📝 Licencia

MapPipe está licenciado bajo [MIT License](LICENSE).

```
Copyright (c) 2026 MapPipe Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## 💬 Comunidad

- 🐛 **Reportar bugs**: [Issues](https://github.com/reyesluis4-png/mappipe/issues)
- 💡 **Sugerencias**: [Discussions](https://github.com/reyesluis4-png/mappipe/discussions)
- 📧 **Contacto**: reyes.luis4@gmail.com
=======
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
>>>>>>> 923915e (feat: release MapPipe v2.1.0)

---

<div align="center">

<<<<<<< HEAD
**⭐ Si te gusta MapPipe, dale una estrella en GitHub — ¡nos ayuda mucho!**
=======
⭐ **Si te es útil, dale una estrella en GitHub** ⭐
>>>>>>> 923915e (feat: release MapPipe v2.1.0)

</div>
