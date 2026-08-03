"""MapPipe Core Dataset — Estructuras de datos geoespaciales."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple
import numpy as np


@dataclass
class RasterDataset:
    """Dataset raster con metadatos espaciales.

    FIX-11: usa @dataclass para permitir dataclasses.replace()
    sin mutar la instancia original.
    """
    data: Optional[np.ndarray] = None
    bands: int = 0
    crs: str = "EPSG:4326"
    transform: List[float] = field(default_factory=lambda: [0, 1, 0, 0, 0, -1])
    width: int = 0
    height: int = 0
    dtype: str = "float32"
    nodata: Optional[float] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if self.data is not None:
            if self.data.ndim == 2:
                self.bands = 1
                self.height, self.width = self.data.shape
            elif self.data.ndim == 3:
                self.bands = self.data.shape[0]
                self.height, self.width = self.data.shape[1:]

    @property
    def shape(self) -> Tuple[int, ...]:
        if self.data is None:
            return ()
        return self.data.shape

    def copy(self) -> "RasterDataset":
        """Devuelve una copia profunda del dataset."""
        import copy
        return copy.deepcopy(self)
