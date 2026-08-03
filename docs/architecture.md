# 🏗️ Arquitectura de MapPipe

## Visión general

MapPipe es una plataforma ETL (Extract, Transform, Load) geoespacial diseñada para ser:

- **Modular:** cada transformador es independiente
- **Extensible:** plugins de terceros vía entry points
- **Visual:** diseño de pipelines sin código
- **Escalable:** workers asíncronos con Celery

## Diagrama de componentes

```
┌─────────────────────────────────────────────────────────────┐
│                         USUARIO                              │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │      Navegador          │
        │  ┌──────────────────┐   │
        │  │  Canvas (SVG)    │   │  ← Drag & drop de nodos
        │  │  Properties      │   │  ← Formularios dinámicos
        │  │  MapLibre GL     │   │  ← Preview cartográfico
        │  └──────────────────┘   │
        └────────────┬────────────┘
                     │ HTTP / WebSocket
        ┌────────────┴────────────┐
        │      Nginx (Proxy)      │
        └────────────┬────────────┘
                     │
        ┌────────────┴────────────┐
        │    FastAPI / Flask      │
        │  ┌──────────────────┐   │
        │  │  API REST        │   │  ← /pipelines, /jobs, /transformers
        │  │  Auth (JWT)      │   │
        │  │  Upload          │   │
        │  └──────────────────┘   │
        └────────────┬────────────┘
                     │
        ┌────────────┴────────────┐
        │    Engine (DAG)         │  ← Resuelve dependencias y ejecuta
        │  ┌──────────────────┐   │
        │  │  Celery Workers  │   │  ← Tareas pesadas en background
        │  │  Redis (Queue)   │   │
        │  └──────────────────┘   │
        └────────────┬────────────┘
                     │
        ┌────────────┴────────────┐
        │    Almacenamiento       │
        │  ┌──────────────────┐   │
        │  │  PostGIS         │   │  ← Datos vectoriales + raster tiles
        │  │  SpatiaLite      │   │  ← Proyectos portátiles
        │  │  File Storage    │   │  ← Archivos temporales
        │  └──────────────────┘   │
        └─────────────────────────┘
```

## Flujo de ejecución de un pipeline

1. **Usuario** diseña pipeline en canvas (nodos + conexiones)
2. **Frontend** serializa DAG y envía POST `/api/v1/pipelines`
3. **Backend** valida topología (sin ciclos, entradas/salidas correctas)
4. **Engine** encola tareas en Celery con dependencias resueltas
5. **Worker** ejecuta transformadores en orden topológico
6. **Resultados** se almacenan en PostGIS o archivos según el Writer final
7. **Progreso** se notifica al frontend vía polling o WebSocket

## Decisiones de diseño

| Decisión | Justificación |
|----------|---------------|
| Vanilla JS (no React/Vue) | Menor complejidad, sin build step, fácil de mantener |
| FastAPI + Flask híbrido | Flask para estabilidad inmediata, FastAPI para futura migración async |
| PostGIS + SpatiaLite | PostGIS para producción, SpatiaLite para field work sin servidor |
| Celery + Redis | Escalabilidad horizontal de workers sin bloquear la API |
| Docker Compose | Despliegue reproducible en cualquier entorno |
| Entry points para plugins | Estándar Python, compatible con PyPI |

## Seguridad

- `_safe_eval()` en `RasterCalculator` elimina `eval()` (v2.1.0)
- JWT para autenticación de usuarios
- API Keys para servicios de integración
- Rate limiting en Nginx

## Escalabilidad futura

- Kubernetes para orquestación de workers
- MinIO/S3 para almacenamiento de objetos raster
- WebSocket para streaming de progreso en tiempo real
- Plugin marketplace con sandboxing
