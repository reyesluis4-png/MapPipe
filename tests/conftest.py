"""Fixtures compartidas para pytest."""

import pytest
import numpy as np
from mappipe.core.dataset import RasterDataset
from mappipe.core.pipeline import TransformerConfig


@pytest.fixture
def sample_raster():
    """Dataset raster de 4 bandas, 50x50 píxeles."""
    return RasterDataset(
        data=np.random.rand(4, 50, 50).astype(np.float32),
        bands=4,
        crs="EPSG:4326",
        transform=[0, 1, 0, 0, 0, -1],
    )


@pytest.fixture
def sample_config():
    """Configuración vacía de transformador."""
    return TransformerConfig(params={})
