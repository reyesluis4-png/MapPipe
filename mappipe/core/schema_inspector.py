"""MapPipe Schema Inspector — Lectura de esquemas para múltiples formatos."""

import os
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field


@dataclass
class FieldSchema:
    """Esquema de un campo individual."""
    name: str
    type: str  # 'integer', 'real', 'string', 'date', 'geometry'
    length: Optional[int] = None
    precision: Optional[int] = None
    description: Optional[str] = None


@dataclass
class DatasetSchema:
    """Esquema completo de un dataset."""
    filename: str
    format: str  # 'ESRI Shapefile', 'GeoJSON', 'CSV', 'XLSX', 'DBF'
    fields: List[FieldSchema] = field(default_factory=list)
    geometry_type: Optional[str] = None  # 'Point', 'LineString', 'Polygon', etc.
    feature_count: Optional[int] = None
    crs: Optional[str] = None
    error: Optional[str] = None


def inspect_shapefile(filepath: str) -> DatasetSchema:
    """Inspecciona un archivo Shapefile (.shp)."""
    try:
        from osgeo import ogr
        
        datasource = ogr.Open(filepath)
        if not datasource:
            return DatasetSchema(
                filename=os.path.basename(filepath),
                format='ESRI Shapefile',
                error=f"No se pudo abrir el archivo: {filepath}"
            )
        
        layer = datasource.GetLayer(0)
        if not layer:
            return DatasetSchema(
                filename=os.path.basename(filepath),
                format='ESRI Shapefile',
                error="No se encontró ninguna capa en el Shapefile"
            )
        
        fields = []
        layer_defn = layer.GetLayerDefn()
        for i in range(layer_defn.GetFieldCount()):
            field_defn = layer_defn.GetFieldDefn(i)
            field_type = field_defn.GetTypeName()
            
            # Mapeo de tipos OGR a tipos simples
            type_map = {
                'Integer': 'integer',
                'Integer64': 'integer',
                'Real': 'real',
                'String': 'string',
                'Date': 'date',
                'DateTime': 'datetime',
                'Binary': 'binary'
            }
            
            fields.append(FieldSchema(
                name=field_defn.GetNameRef(),
                type=type_map.get(field_type, 'string'),
                length=field_defn.GetWidth() or None,
                precision=field_defn.GetPrecision() or None
            ))
        
        # Tipo de geometría
        geom_type = layer.GetGeomType()
        geom_type_name = ogr.GeometryTypeToName(geom_type)
        if geom_type_name == 'Unknown':
            geom_type_name = None
        
        # CRS
        spatial_ref = layer.GetSpatialRef()
        crs = None
        if spatial_ref:
            crs = spatial_ref.ExportToPrettyWkt() or spatial_ref.GetName()
        
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='ESRI Shapefile',
            fields=fields,
            geometry_type=geom_type_name,
            feature_count=layer.GetFeatureCount(),
            crs=crs
        )
        
    except Exception as e:
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='ESRI Shapefile',
            error=str(e)
        )


def inspect_geojson(filepath: str) -> DatasetSchema:
    """Inspecciona un archivo GeoJSON."""
    try:
        import json
        
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if data.get('type') != 'FeatureCollection':
            return DatasetSchema(
                filename=os.path.basename(filepath),
                format='GeoJSON',
                error="El archivo no es un FeatureCollection válido"
            )
        
        features = data.get('features', [])
        if not features:
            return DatasetSchema(
                filename=os.path.basename(filepath),
                format='GeoJSON',
                fields=[],
                feature_count=0
            )
        
        # Inferir esquema del primer feature
        first_feature = features[0]
        properties = first_feature.get('properties', {})
        
        fields = []
        for name, value in properties.items():
            if isinstance(value, int):
                field_type = 'integer'
            elif isinstance(value, float):
                field_type = 'real'
            elif isinstance(value, str):
                field_type = 'string'
            elif isinstance(value, bool):
                field_type = 'boolean'
            else:
                field_type = 'string'
            
            fields.append(FieldSchema(name=name, type=field_type))
        
        # Tipo de geometría
        geom = first_feature.get('geometry')
        geom_type = geom.get('type') if geom else None
        
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='GeoJSON',
            fields=fields,
            geometry_type=geom_type,
            feature_count=len(features)
        )
        
    except Exception as e:
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='GeoJSON',
            error=str(e)
        )


def inspect_csv(filepath: str) -> DatasetSchema:
    """Inspecciona un archivo CSV."""
    try:
        import csv
        
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            
            if not headers:
                return DatasetSchema(
                    filename=os.path.basename(filepath),
                    format='CSV',
                    fields=[],
                    error="El CSV no tiene cabeceras"
                )
            
            # Leer primera fila para inferir tipos
            first_row = next(reader, None)
            
            fields = []
            for header in headers:
                value = first_row.get(header, '') if first_row else ''
                
                # Inferir tipo
                if value.isdigit() or (value.startswith('-') and value[1:].isdigit()):
                    field_type = 'integer'
                else:
                    try:
                        float(value)
                        field_type = 'real'
                    except ValueError:
                        field_type = 'string'
                
                fields.append(FieldSchema(name=header, type=field_type))
            
            return DatasetSchema(
                filename=os.path.basename(filepath),
                format='CSV',
                fields=fields,
                feature_count=None  # No contamos todas las filas por performance
            )
            
    except Exception as e:
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='CSV',
            error=str(e)
        )


def inspect_dbf(filepath: str) -> DatasetSchema:
    """Inspecciona un archivo DBF (dBase)."""
    try:
        from dbfread import DBF
        
        table = DBF(filepath)
        
        fields = []
        for field in table.fields:
            type_map = {
                'N': 'real',
                'F': 'real',
                'I': 'integer',
                'C': 'string',
                'D': 'date',
                'L': 'boolean',
                'M': 'string'
            }
            
            fields.append(FieldSchema(
                name=field.name,
                type=type_map.get(field.type, 'string'),
                length=field.length
            ))
        
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='DBF',
            fields=fields
        )
        
    except Exception as e:
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='DBF',
            error=str(e)
        )


def inspect_excel(filepath: str, sheet_name: Optional[str] = None) -> DatasetSchema:
    """Inspecciona un archivo Excel (.xlsx o .xls)."""
    try:
        import pandas as pd
        
        # Determinar engine según extensión
        if filepath.endswith('.xls'):
            engine = 'xlrd'
        else:
            engine = 'openpyxl'
        
        # Leer solo la primera hoja si no se especifica
        if sheet_name is None:
            xl_file = pd.ExcelFile(filepath, engine=engine)
            sheet_name = xl_file.sheet_names[0]
        
        df = pd.read_excel(filepath, sheet_name=sheet_name, nrows=10)
        
        fields = []
        for col in df.columns:
            dtype = df[col].dtype
            
            if 'int' in str(dtype):
                field_type = 'integer'
            elif 'float' in str(dtype):
                field_type = 'real'
            elif 'bool' in str(dtype):
                field_type = 'boolean'
            elif 'datetime' in str(dtype):
                field_type = 'datetime'
            else:
                field_type = 'string'
            
            fields.append(FieldSchema(name=str(col), type=field_type))
        
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='XLSX' if filepath.endswith('.xlsx') else 'XLS',
            fields=fields
        )
        
    except Exception as e:
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='XLSX/XLS',
            error=str(e)
        )


def inspect_dataset(filepath: str) -> DatasetSchema:
    """
    Inspecciona un dataset y devuelve su esquema.
    Detecta automáticamente el formato según la extensión.
    """
    if not os.path.exists(filepath):
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='Unknown',
            error=f"El archivo no existe: {filepath}"
        )
    
    ext = os.path.splitext(filepath)[1].lower()
    
    inspectors = {
        '.shp': inspect_shapefile,
        '.geojson': inspect_geojson,
        '.json': inspect_geojson,
        '.csv': inspect_csv,
        '.dbf': inspect_dbf,
        '.xlsx': inspect_excel,
        '.xls': inspect_excel
    }
    
    inspector = inspectors.get(ext)
    if not inspector:
        return DatasetSchema(
            filename=os.path.basename(filepath),
            format='Unknown',
            error=f"Formato no soportado: {ext}"
        )
    
    return inspector(filepath)


def schema_to_dict(schema: DatasetSchema) -> Dict[str, Any]:
    """Convierte un DatasetSchema a diccionario para serialización JSON."""
    return {
        'filename': schema.filename,
        'format': schema.format,
        'fields': [
            {
                'name': f.name,
                'type': f.type,
                'length': f.length,
                'precision': f.precision
            }
            for f in schema.fields
        ],
        'geometry_type': schema.geometry_type,
        'feature_count': schema.feature_count,
        'crs': schema.crs,
        'error': schema.error
    }
