"""MapPipe Core Pipeline — Base para transformadores."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
import time


@dataclass
class TransformerConfig:
    """Configuración de un transformador."""
    params: Dict[str, Any] = field(default_factory=dict)
    inputs: List[str] = field(default_factory=list)
    outputs: List[str] = field(default_factory=list)


class TransformerBase:
    """Clase base para todos los transformadores de MapPipe."""

    def __init__(self, config: TransformerConfig):
        self.config = config
        self.status = "idle"
        self.logs: List[str] = []
        self.start_time: Optional[float] = None
        self.end_time: Optional[float] = None

    def execute(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Ejecuta el transformador. Debe ser sobrescrito por subclases."""
        raise NotImplementedError("Subclase debe implementar execute()")

    def log_step(self, message: str):
        """Registra un paso en el log del transformador."""
        timestamp = time.strftime("%H:%M:%S")
        self.logs.append(f"[{timestamp}] {message}")

    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        """Wrapper que mide tiempo y captura estado."""
        self.start_time = time.time()
        self.status = "running"
        try:
            result = self.execute(inputs)
            self.status = "success"
            return result
        except Exception as e:
            self.status = "error"
            self.log_step(f"ERROR: {e}")
            raise
        finally:
            self.end_time = time.time()
