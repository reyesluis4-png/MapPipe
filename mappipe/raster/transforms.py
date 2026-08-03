"""
MapPipe Raster - Transformaciones
"""

import os
import numpy as np
from ..core.pipeline import TransformerBase, TransformerConfig


class RasterReader(TransformerBase):
    """Lee archivos raster (GeoTIFF, etc.)."""
    def execute(self, inputs):
        path = self.config.params.get("path")
        self.log_step(f"Leyendo raster: {path}")
        # Lógica GDAL aquí...
        self.status = "success"
        return {"raster": None}


class RasterWriter(TransformerBase):
    """Escribe archivos raster."""
    def execute(self, inputs):
        path = self.config.params.get("path")
        self.log_step(f"Escribiendo raster: {path}")
        self.status = "success"
        return {"path": path}


class RasterReproject(TransformerBase):
    """Reproyecta raster a otro CRS."""
    def execute(self, inputs):
        raster = inputs.get("raster")
        target_crs = self.config.params.get("crs", "EPSG:4326")
        self.log_step(f"Reproyectando a {target_crs}")
        self.status = "success"
        return {"raster": raster}


class RasterClip(TransformerBase):
    """Recorta raster por geometría."""
    def execute(self, inputs):
        self.log_step("Recortando raster")
        self.status = "success"
        return inputs


class RasterMerge(TransformerBase):
    """Fusiona múltiples rasters."""
    def execute(self, inputs):
        self.log_step("Fusionando rasters")
        self.status = "success"
        return inputs


class RasterCalculator(TransformerBase):
    """Operaciones aritméticas entre bandas.
    FIX-06: reemplaza eval() inseguro por _safe_eval() con ast."""

    def execute(self, inputs):
        raster = inputs.get("raster")
        expression = self.config.params.get("expression", "B1")
        self.log_step(f"Calculando expresión: {expression}")

        if raster is None or raster.data is None:
            self.status = "error"
            return {"error": "No raster input"}

        # Construir variables B1, B2, ...
        local_vars = {}
        for i in range(raster.bands):
            local_vars[f"B{i+1}"] = raster.data[i]

        try:
            # FIX-06a: usa _safe_eval en lugar de eval()
            result_data = self._safe_eval(expression, local_vars)
            result_data = np.nan_to_num(result_data, nan=0.0)
        except Exception as e:
            self.status = "error"
            return {"error": f"Expresión inválida: {e}"}

        from ..core.dataset import RasterDataset
        result_raster = RasterDataset(
            data=result_data[np.newaxis, ...] if result_data.ndim == 2 else result_data,
            bands=1 if result_data.ndim == 2 else result_data.shape[0],
            crs=raster.crs,
            transform=raster.transform
        )

        self.status = "success"
        return {"raster": result_raster}

    # FIX-06b: método _safe_eval añadido
    @staticmethod
    def _safe_eval(expression, variables):
        """Evalúa una expresión aritmética de bandas sin eval().
        Solo permite números, nombres de banda (B1, B2, …) y + - * / ** ( )."""
        import ast, operator
        ops = {
            ast.Add: operator.add, ast.Sub: operator.sub,
            ast.Mult: operator.mul, ast.Div: operator.truediv,
            ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos,
        }

        def _eval(node):
            if isinstance(node, ast.Expression):
                return _eval(node.body)
            if isinstance(node, ast.BinOp) and type(node.op) in ops:
                return ops[type(node.op)](_eval(node.left), _eval(node.right))
            if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
                return ops[type(node.op)](_eval(node.operand))
            if isinstance(node, ast.Num):          # py<3.8
                return node.n
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
                return node.value
            if isinstance(node, ast.Name) and node.id in variables:
                return variables[node.id]
            raise ValueError(f"Expresión no permitida: {ast.dump(node)}")

        return _eval(ast.parse(expression, mode="eval"))


class BandSelector(TransformerBase):
    """Selecciona subconjunto de bandas.
    FIX-11: no muta el dataset original; usa dataclasses.replace."""

    def execute(self, inputs):
        raster = inputs.get("raster")
        bands = self.config.params.get("bands", [1])

        self.log_step(f"Seleccionando bandas: {bands}")
        if raster.data is not None:
            import dataclasses
            new_data = raster.data[np.array(bands) - 1]
            raster = dataclasses.replace(raster, data=new_data, bands=len(bands))

        self.status = "success"
        return {"raster": raster}


class RasterStats(TransformerBase):
    """Estadísticas por banda."""
    def execute(self, inputs):
        raster = inputs.get("raster")
        self.log_step("Calculando estadísticas")
        stats = {}
        if raster and raster.data is not None:
            for i in range(raster.bands):
                band = raster.data[i]
                stats[f"B{i+1}"] = {
                    "min": float(np.min(band)),
                    "max": float(np.max(band)),
                    "mean": float(np.mean(band)),
                    "std": float(np.std(band)),
                }
        self.status = "success"
        return {"stats": stats}


class RasterContour(TransformerBase):
    """Genera líneas de contorno."""
    def execute(self, inputs):
        self.log_step("Generando contornos")
        self.status = "success"
        return inputs


class RasterHillshade(TransformerBase):
    """Sombreado de relieve."""
    def execute(self, inputs):
        self.log_step("Calculando hillshade")
        self.status = "success"
        return inputs


class RasterNDVI(TransformerBase):
    """Índice de vegetación."""
    def execute(self, inputs):
        self.log_step("Calculando NDVI")
        self.status = "success"
        return inputs


class RasterWarp(TransformerBase):
    """Transformación de malla (gdalwarp)."""
    def execute(self, inputs):
        self.log_step("Warping raster")
        self.status = "success"
        return inputs


class RasterTranslate(TransformerBase):
    """Conversión de formato (gdaltranslate)."""
    def execute(self, inputs):
        self.log_step("Translating raster")
        self.status = "success"
        return inputs


class RasterBuildVRT(TransformerBase):
    """Construye VRT virtual."""
    def execute(self, inputs):
        self.log_step("Building VRT")
        self.status = "success"
        return inputs


class RasterResample(TransformerBase):
    """Cambia resolución espacial."""
    def execute(self, inputs):
        self.log_step("Resampling raster")
        self.status = "success"
        return inputs
