#!/usr/bin/env python3
"""
Ejemplo: Pipeline básico de raster
Lee un GeoTIFF, calcula NDVI, y escribe resultado.
"""

from mappipe.core.pipeline import TransformerConfig
from mappipe.raster.transforms import (
    RasterReader, RasterCalculator, RasterWriter
)

# Configuración de nodos
reader_cfg = TransformerConfig(params={"path": "/data/sentinel.tif"})
calc_cfg = TransformerConfig(params={"expression": "(B4 - B3) / (B4 + B3)"})
writer_cfg = TransformerConfig(params={"path": "/data/ndvi_output.tif", "compress": "LZW"})

# Instanciar transformadores
reader = RasterReader(reader_cfg)
calc = RasterCalculator(calc_cfg)
writer = RasterWriter(writer_cfg)

# Ejecutar pipeline
print("🚀 Ejecutando pipeline NDVI...")
result = reader.execute({})
print(f"  Reader: {reader.status}")

result = calc.execute(result)
print(f"  Calculator: {calc.status}")

result = writer.execute(result)
print(f"  Writer: {writer.status}")

print(f"\n✅ Pipeline completado. Resultado: {result}")
