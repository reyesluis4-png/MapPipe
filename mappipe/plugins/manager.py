"""MapPipe Plugin Manager — Registro dinámico de transformadores."""

import importlib
import pkgutil
from typing import Dict, List, Type
from ..core.pipeline import TransformerBase


class PluginManager:
    """Gestiona transformadores de terceros vía entry points."""

    def __init__(self):
        self._registry: Dict[str, Type[TransformerBase]] = {}

    def register(self, name: str, transformer_class: Type[TransformerBase]):
        """Registra un transformador manualmente."""
        if not issubclass(transformer_class, TransformerBase):
            raise TypeError(f"{transformer_class} debe heredar de TransformerBase")
        self._registry[name] = transformer_class

    def discover(self, package_name: str = "mappipe_plugins"):
        """Descubre plugins instalados vía entry points."""
        try:
            import importlib.metadata as imeta
            eps = imeta.entry_points()
            if hasattr(eps, "select"):
                for ep in eps.select(group="mappipe.transformers"):
                    cls = ep.load()
                    self.register(ep.name, cls)
            else:
                for ep in eps.get("mappipe.transformers", []):
                    cls = ep.load()
                    self.register(ep.name, cls)
        except Exception:
            pass  # Sin plugins instalados

    def list(self) -> List[str]:
        return list(self._registry.keys())

    def get(self, name: str) -> Type[TransformerBase]:
        return self._registry.get(name)
