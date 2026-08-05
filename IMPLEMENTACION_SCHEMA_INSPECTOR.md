# Implementación: Schema Inspector para MapPipe

## Resumen
Se ha implementado una funcionalidad similar a FME que permite visualizar los campos de un archivo geoespacial directamente en el lienzo de MapPipe, con puertos activos para cada campo que permiten conexiones específicas a transformadores.

## Archivos Modificados/Creados

### 1. Backend - API REST (`/workspace/mappipe/api/server.py`)
- **Nuevos endpoints:**
  - `POST /api/v1/schema/inspect`: Inspecciona archivos subidos y devuelve su esquema
  - `POST /api/v1/schema/inspect-path`: Inspecciona archivos por ruta absoluta
- **Nuevos transformers registrados:** Read Shapefile, Read GeoJSON, Read CSV, Read Excel, Write Shapefile, Buffer, Clip, Dissolve

### 2. Backend - Schema Inspector (`/workspace/mappipe/core/schema_inspector.py`) ✨ NUEVO
- **Clases:**
  - `FieldSchema`: Esquema de un campo individual (nombre, tipo, longitud, precisión)
  - `DatasetSchema`: Esquema completo del dataset
- **Funciones inspectoras:**
  - `inspect_shapefile()`: Para archivos .shp usando GDAL/OGR
  - `inspect_geojson()`: Para archivos GeoJSON
  - `inspect_csv()`: Para archivos CSV
  - `inspect_dbf()`: Para archivos DBF (dBase)
  - `inspect_excel()`: Para archivos Excel (.xlsx, .xls) usando pandas
  - `inspect_dataset()`: Función principal que detecta automáticamente el formato
  - `schema_to_dict()`: Serialización a JSON

### 3. Frontend - API Client (`/workspace/web/js/api.js`)
- **Nuevas funciones:**
  - `inspectSchema(file)`: Envía archivo al backend y recibe el esquema
  - `inspectSchemaByPath(filepath)`: Inspecciona archivo por ruta
  - `window.MapPipeAPI`: Objeto global para acceso desde otros módulos

### 4. Frontend - Canvas (`/workspace/web/js/canvas.js`)
- **Modificaciones en `renderNode()`:**
  - Detección automática de nodos reader
  - Cálculo dinámico de altura según número de campos
  - Renderizado de puertos individuales por campo (color verde claro)
  - Etiquetas de nombre de campo junto a cada puerto
  - Puerto principal solo para nodos sin campos o procesadores
- **Nueva función `loadNodeSchema(node, file)`:** Carga y aplica esquema a un nodo

### 5. Frontend - Properties Panel (`/workspace/web/js/properties.js`)
- **Nuevos esquemas para readers:**
  - Read Shapefile (soporta múltiples archivos .shp, .shx, .dbf, .prj)
  - Read GeoJSON
  - Read CSV (con selector de delimitador)
  - Read Excel (con selector de hoja)
- **Callback `onFileChange`:** Ejecuta carga automática de esquema al seleccionar archivo

### 6. Datos de Test (`/workspace/test_data/`)
- `sample.geojson`: Archivo GeoJSON de prueba con 2 features
- `sample.csv`: Archivo CSV de prueba con 4 registros

## Flujo de Uso

1. **Usuario arrastra un "Read Shapefile" al canvas**
2. **Selecciona archivo en el panel de propiedades**
3. **El frontend llama a `inspectSchema()` enviando el archivo**
4. **El backend analiza el archivo y devuelve:**
   ```json
   {
     "filename": "ejemplo.shp",
     "format": "ESRI Shapefile",
     "fields": [
       {"name": "id", "type": "integer"},
       {"name": "nombre", "type": "string"},
       {"name": "area", "type": "real"}
     ],
     "geometry_type": "Polygon",
     "feature_count": 150
   }
   ```
5. **El nodo se re-renderiza mostrando:**
   - Altura expandida según número de campos
   - Puertos verdes individuales para cada campo
   - Etiquetas con nombres de campo
6. **Usuario puede conectar campos específicos a transformadores**

## Formatos Soportados

| Formato | Extensión | Campos | Geometría | CRS |
|---------|-----------|--------|-----------|-----|
| ESRI Shapefile | .shp | ✅ | ✅ | ✅ |
| GeoJSON | .geojson, .json | ✅ | ✅ | ✅ |
| CSV | .csv | ✅ | ❌ | ❌ |
| DBF | .dbf | ✅ | ❌ | ❌ |
| Excel | .xlsx, .xls | ✅ | ❌ | ❌ |

## Comandos de Prueba

```bash
# Probar inspector de esquemas
python3 -c "from mappipe.core.schema_inspector import inspect_dataset; print(inspect_dataset('/workspace/test_data/sample.geojson'))"

# Probar endpoint API
python3 -c "from mappipe.api.server import create_app; app = create_app(); client = app.test_client(); print(client.get('/api/v1/transformers').get_json())"

# Iniciar servidor
python3 /workspace/mappipe/api/server.py
```

## Mejoras Futuras

1. **Soporte para más formatos:** KML, GPKG, GeoPackage, PostGIS
2. **Vista previa de datos:** Mostrar primeras filas en tooltip
3. **Filtrado de campos:** Permitir seleccionar qué campos exponer
4. **Tipos complejos:** Soporte para arrays, objetos anidados
5. **Validación de esquema:** Verificar consistencia de tipos
6. **Caché de esquemas:** Evitar re-inspeccionar archivos no modificados

## Integración con FME

Esta implementación emula el comportamiento de FME Workbench donde:
- Los readers muestran dinámicamente sus puertos de salida
- Cada atributo/campo es accesible individualmente
- El esquema se determina al configurar el archivo de entrada
- Los puertos están etiquetados para fácil identificación
