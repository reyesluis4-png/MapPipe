#!/usr/bin/env python3
"""
Ejemplo: Cambiar resolución de un raster
"""

from mappipe.core.pipeline import TransformerConfig
from mappipe.raster.transforms import RasterReader, RasterResample, RasterWriter

reader = RasterReader(TransformerConfig(params={"path": "/data/hires.tif"}))
resample = RasterResample(TransformerConfig(params={"scale_factor": 0.5, "method": "bilinear"}))
writer = RasterWriter(TransformerConfig(params={"path": "/data/lowres.tif"}))

result = reader.execute({})
result = resample.execute(result)
result = writer.execute(result)

print(f"Resample completado: {result}")
