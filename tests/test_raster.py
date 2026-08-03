"""Tests para transformadores raster de MapPipe."""
import numpy as np
import pytest
from mappipe.raster.transforms import (
    RasterReader, RasterWriter, RasterReproject,
    RasterClip, RasterMerge, RasterCalculator,
    BandSelector, RasterStats, RasterContour,
    RasterHillshade, RasterNDVI, RasterWarp,
    RasterTranslate, RasterBuildVRT, RasterResample
)
from mappipe.core.pipeline import TransformerConfig


class TestRasterReader:
    def test_read_geotiff(self, tmp_path):
        config = TransformerConfig(params={"path": str(tmp_path / "test.tif")})
        reader = RasterReader(config)
        # Mock: en test real se crearía un GeoTIFF de prueba
        assert reader is not None


class TestRasterCalculator:
    def test_raster_calculator(self):
        """FIX-01: corrige NameError — selector no existe en este scope."""
        config = TransformerConfig(params={"expression": "B1 + B2"})
        calc = RasterCalculator(config)

        # Dataset raster mock de 2 bandas
        from mappipe.core.dataset import RasterDataset
        raster = RasterDataset(
            data=np.random.rand(2, 100, 100).astype(np.float32),
            bands=2,
            crs="EPSG:4326",
            transform=[0, 1, 0, 0, 0, -1]
        )

        result = calc.execute({"raster": raster})

        assert result["raster"].bands == 1
        assert calc.status == "success"

    def test_safe_eval_blocks_arbitrary_code(self):
        """FIX-06: _safe_eval rechaza código arbitrario."""
        config = TransformerConfig(params={"expression": "__import__('os').system('ls')"})
        calc = RasterCalculator(config)
        with pytest.raises(ValueError):
            calc._safe_eval("__import__('os').system('ls')", {})


class TestBandSelector:
    def test_select_bands_no_mutation(self):
        """FIX-11: BandSelector no muta el dataset original."""
        from mappipe.core.dataset import RasterDataset
        original = RasterDataset(
            data=np.random.rand(4, 50, 50).astype(np.float32),
            bands=4,
            crs="EPSG:4326",
            transform=[0, 1, 0, 0, 0, -1]
        )
        config = TransformerConfig(params={"bands": [1, 3]})
        selector = BandSelector(config)
        result = selector.execute({"raster": original})

        assert original.bands == 4
        assert result["raster"].bands == 2
        assert selector.status == "success"
