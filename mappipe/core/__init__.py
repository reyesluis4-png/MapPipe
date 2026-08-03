"""MapPipe Core — Motor de pipelines y datasets."""

from .pipeline import TransformerBase, TransformerConfig
from .dataset import RasterDataset

__all__ = ["TransformerBase", "TransformerConfig", "RasterDataset"]
