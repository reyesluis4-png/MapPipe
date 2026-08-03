# MapPipe API Reference

## Estado del sistema

```http
GET /api/v1/health
```

**Response:**
```json
{
  "status": "ok",
  "version": "2.1.0",
  "transformers": 15
}
```

## Pipelines

### Listar pipelines
```http
GET /api/v1/pipelines
```

### Crear pipeline
```http
POST /api/v1/pipelines
Content-Type: application/json

{
  "name": "ndvi_pipeline",
  "nodes": [
    {"id": "read", "transformer": "Read GeoTIFF", "params": {"path": "/data/input.tif"}},
    {"id": "calc", "transformer": "Calculator", "params": {"expression": "(B4 - B3) / (B4 + B3)"}},
    {"id": "write", "transformer": "Write GeoTIFF", "params": {"path": "/data/ndvi.tif"}}
  ],
  "edges": [
    {"from": "read", "to": "calc"},
    {"from": "calc", "to": "write"}
  ]
}
```

### Ejecutar pipeline
```http
POST /api/v1/pipelines/{id}/execute
```

## Jobs

### Estado de ejecución
```http
GET /api/v1/jobs/{id}
```

**Response:**
```json
{
  "id": "job-123",
  "status": "running",
  "progress": 67,
  "logs": ["Leyendo raster...", "Calculando NDVI..."]
}
```

## Transformadores

### Listar disponibles
```http
GET /api/v1/transformers
```

**Response:**
```json
{
  "categories": [
    {
      "id": "raster",
      "label": "Raster",
      "count": 15,
      "items": ["Read GeoTIFF", "Write GeoTIFF", "Reproject", "Clip", "Merge", "Calculator", "Band Selector", "Contour", "Hillshade", "NDVI", "Warp", "Translate", "Build VRT", "Resample", "Stats"]
    },
    {
      "id": "vector",
      "label": "Vector",
      "count": 0,
      "status": "coming_soon"
    },
    {
      "id": "smallworld",
      "label": "Smallworld",
      "count": 0,
      "status": "coming_soon"
    }
  ]
}
```

## Conexiones

### Registrar conexión de datos
```http
POST /api/v1/connections
Content-Type: application/json

{
  "name": "postgis_prod",
  "type": "postgis",
  "host": "localhost",
  "port": 5432,
  "database": "mappipe",
  "user": "mappipe",
  "password": "***"
}
```

## Upload

### Subir archivo
```http
POST /api/v1/upload
Content-Type: multipart/form-data

file=@/ruta/al/archivo.tif
```
