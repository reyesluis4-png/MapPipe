<div align="center">

# 🔷 MapPipe

**Plataforma open source para diseño y ejecución de flujos de transformación de datos espaciales**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?logo=fastapi)](https://fastapi.tiangolo.com)
[![MapLibre](https://img.shields.io/badge/MapLibre-GL-3965B1)](https://maplibre.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Contributions](https://img.shields.io/badge/Contributions-Welcome-brightgreen.svg)](CONTRIBUTING.md)

[🚀 Demo en vivo](#demo) · [📖 Documentación](#documentación) · [🤝 Contribuir](#cómo-contribuir) · [📜 Roadmap](#roadmap)

</div>

---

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

---

## ✨ Características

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

---

## 🏗️ Arquitectura

```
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
```

---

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
```

---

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

---

<div align="center">

**⭐ Si te gusta MapPipe, dale una estrella en GitHub — ¡nos ayuda mucho!**

</div>
