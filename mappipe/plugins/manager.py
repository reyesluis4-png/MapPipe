"""MapPipe Plugin Manager — Registro dinámico de transformadores."""

import importlib
import pkgutil
import logging
import inspect
from typing import Dict, List, Type, Optional, Any
from dataclasses import dataclass, field
from ..core.pipeline import TransformerBase


logger = logging.getLogger(__name__)


@dataclass
class PluginMetadata:
    """Metadatos de un plugin registrado."""
    name: str
    class_type: Type[TransformerBase]
    description: str = ""
    version: str = "1.0.0"
    author: str = ""
    registered_at: float = field(default_factory=lambda: __import__('time').time())


class PluginManager:
    """Gestiona transformadores de terceros vía entry points."""

    def __init__(self):
        self._registry: Dict[str, Type[TransformerBase]] = {}
        self._metadata: Dict[str, PluginMetadata] = {}

    def _validate_execute_method(self, transformer_class: Type[TransformerBase]) -> bool:
        """Valida que la clase implemente correctamente el método execute()."""
        if not hasattr(transformer_class, 'execute'):
            return False
        
        execute_method = getattr(transformer_class, 'execute')
        
        # Verificar que no sea el método base (no implementado)
        if execute_method is TransformerBase.execute:
            return False
        
        # Validar firma del método: debe tener signature (self, inputs: Dict[str, Any]) -> Dict[str, Any]
        try:
            sig = inspect.signature(execute_method)
            params = list(sig.parameters.values())
            
            # Debe tener al menos 2 parámetros: self e inputs
            if len(params) < 2:
                logger.warning(f"El método execute() de {transformer_class.__name__} tiene menos de 2 parámetros")
                return False
            
            # El segundo parámetro debe ser 'inputs'
            if params[1].name != 'inputs':
                logger.warning(f"El segundo parámetro de execute() en {transformer_class.__name__} debe llamarse 'inputs'")
                return False
            
            # Verificar que tenga retorno de tipo Dict
            if sig.return_annotation == inspect.Signature.empty:
                logger.info(f"El método execute() de {transformer_class.__name__} no tiene anotación de retorno")
            
            return True
        except Exception as e:
            logger.error(f"Error validando firma de execute() en {transformer_class.__name__}: {e}")
            return False

    def register(self, name: str, transformer_class: Type[TransformerBase], 
                 metadata: Optional[Dict[str, Any]] = None) -> bool:
        """Registra un transformador manualmente con validación exhaustiva.
        
        Args:
            name: Nombre único para el transformador
            transformer_class: Clase que hereda de TransformerBase
            metadata: Diccionario opcional con metadatos (description, version, author)
        
        Returns:
            True si el registro fue exitoso, False en caso contrario
        
        Raises:
            TypeError: Si la clase no hereda de TransformerBase
            ValueError: Si el nombre ya está registrado o la validación falla
        """
        # Validar herencia
        if not issubclass(transformer_class, TransformerBase):
            raise TypeError(f"{transformer_class} debe heredar de TransformerBase")
        
        # Validar implementación de execute()
        if not self._validate_execute_method(transformer_class):
            raise ValueError(
                f"{transformer_class.__name__} debe implementar el método execute(inputs: Dict[str, Any]) -> Dict[str, Any]"
            )
        
        # Manejar nombres duplicados
        if name in self._registry:
            logger.warning(f"El plugin '{name}' ya está registrado. Sobrescribiendo entrada anterior.")
        
        # Registrar con éxito
        self._registry[name] = transformer_class
        
        # Crear y almacenar metadatos
        plugin_metadata = PluginMetadata(
            name=name,
            class_type=transformer_class,
            description=metadata.get('description', '') if metadata else '',
            version=metadata.get('version', '1.0.0') if metadata else '1.0.0',
            author=metadata.get('author', '') if metadata else ''
        )
        self._metadata[name] = plugin_metadata
        
        logger.info(f"Plugin '{name}' registrado exitosamente ({transformer_class.__name__})")
        return True

    def unregister(self, name: str) -> bool:
        """Desregistra un plugin por nombre.
        
        Args:
            name: Nombre del plugin a desregistrar
        
        Returns:
            True si se desregistró exitosamente, False si el plugin no existía
        """
        if name not in self._registry:
            logger.warning(f"Intento de desregistrar plugin inexistente: '{name}'")
            return False
        
        del self._registry[name]
        if name in self._metadata:
            del self._metadata[name]
        
        logger.info(f"Plugin '{name}' desregistrado exitosamente")
        return True

    def discover(self, package_name: str = "mappipe_plugins"):
        """Descubre plugins instalados vía entry points."""
        try:
            import importlib.metadata as imeta
            eps = imeta.entry_points()
            if hasattr(eps, "select"):
                for ep in eps.select(group="mappipe.transformers"):
                    try:
                        cls = ep.load()
                        self.register(ep.name, cls)
                    except Exception as e:
                        logger.error(f"Error cargando plugin '{ep.name}': {e}")
            else:
                for ep in eps.get("mappipe.transformers", []):
                    try:
                        cls = ep.load()
                        self.register(ep.name, cls)
                    except Exception as e:
                        logger.error(f"Error cargando plugin '{ep.name}': {e}")
        except Exception as e:
            logger.warning(f"No se pudieron descubrir plugins: {e}")

    def validate_config(self, name: str, config_params: Dict[str, Any]) -> bool:
        """Valida la configuración de un plugin antes de su instanciación.
        
        Args:
            name: Nombre del plugin
            config_params: Parámetros de configuración a validar
        
        Returns:
            True si la configuración es válida, False en caso contrario
        """
        transformer_class = self._registry.get(name)
        if not transformer_class:
            logger.error(f"Plugin '{name}' no encontrado para validación de configuración")
            return False
        
        # Aquí se podrían agregar validaciones específicas según el tipo de transformador
        # Por ahora, solo verificamos que la clase exista
        logger.debug(f"Configuración validada para plugin '{name}'")
        return True

    def list(self) -> List[str]:
        """Retorna lista de nombres de plugins registrados."""
        return list(self._registry.keys())

    def list_with_metadata(self) -> List[Dict[str, Any]]:
        """Retorna lista de plugins con sus metadatos."""
        return [
            {
                'name': meta.name,
                'description': meta.description,
                'version': meta.version,
                'author': meta.author,
                'class_name': meta.class_type.__name__
            }
            for meta in self._metadata.values()
        ]

    def get(self, name: str) -> Optional[Type[TransformerBase]]:
        """Obtiene una clase de transformador por nombre."""
        return self._registry.get(name)

    def get_metadata(self, name: str) -> Optional[PluginMetadata]:
        """Obtiene los metadatos de un plugin por nombre."""
        return self._metadata.get(name)

    def count(self) -> int:
        """Retorna el número de plugins registrados."""
        return len(self._registry)
