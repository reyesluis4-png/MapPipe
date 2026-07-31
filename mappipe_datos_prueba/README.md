# Datos de Prueba - Red Electrica

## Archivos incluidos

### 1. postes.csv
15 postes de red electrica con coordenadas en Santiago, Chile.

| Columna | Descripcion |
|---------|-------------|
| id_poste | Identificador unico |
| lat | Latitud (EPSG:4326) |
| lon | Longitud (EPSG:4326) |
| tipo | Tipo de poste |
| material | Material de construccion |
| altura_m | Altura en metros |
| tension_kv | Tension del conductor |
| fecha_instalacion | Fecha de instalacion |

### 2. tramos.geojson
6 tramos de linea electrica conectando los postes.

| Propiedad | Descripcion |
|-----------|-------------|
| id_tramo | Identificador del tramo |
| tension_kv | Tension de operacion |
| material | Tipo de conductor |
| seccion_mm2 | Seccion del conductor |
| longitud_m | Longitud aproximada |

## Como usar en MapPipe

1. Copia estos archivos a una carpeta local, ej:
   C:/MapPipe/datos/

2. En MapPipe, arrastra un "CSV Reader" o "GeoJSON Reader" al canvas

3. Haz clic en el nodo y en "Tabla / Origen" escribe la ruta:
   - Para CSV: C:/MapPipe/datos/postes.csv
   - Para GeoJSON: C:/MapPipe/datos/tramos.geojson

4. Conecta a un transformador (Buffer, Reproject) y luego a un Writer

5. En el Writer, define la ruta de salida, ej:
   C:/MapPipe/salida/red_procesada.geojson

## Sistema de Coordenadas
- Entrada: EPSG:4326 (WGS84)
- Zona: Santiago, Chile
- Si necesitas EPSG:32719 (UTM 19S), usa el transformador "Reproject"
