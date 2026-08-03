# 🛠️ Guía de desarrollo — MapPipe

## Entorno de desarrollo

### Requisitos

- Python 3.11+
- GDAL (para operaciones raster/vector)
- Docker + Docker Compose (opcional pero recomendado)
- Node.js (solo si modificas el frontend con build tools)

### Instalación rápida

```bash
git clone https://github.com/reyesluis4-png/MapPipe.git
cd MapPipe
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -e ".[dev,geospatial,database,async]"
```

### Verificar instalación

```bash
python -c "import mappipe; print(mappipe.__version__)"
pytest tests/ -v
```

## Estructura del proyecto

```
MapPipe/
├── mappipe/              ← Código fuente
│   ├── core/             ← Pipeline engine + dataset
│   ├── raster/           ← Transformadores raster
│   ├── api/              ← Servidor REST
│   └── plugins/          ← Sistema de extensión
├── web/                  ← Frontend SPA
│   ├── index.html
│   ├── css/
│   └── js/
├── tests/                ← Tests pytest
├── docs/                 ← Documentación
├── examples/             ← Scripts de ejemplo
├── docker/               ← Configuración Docker
├── requirements.txt      ← Dependencias runtime
├── pyproject.toml        ← Configuración del paquete
├── run.py                ← Entry point
└── Makefile              ← Comandos comunes
```

## Flujo de trabajo

### 1. Crear feature branch

```bash
git checkout develop
git pull origin develop
git checkout -b feature/mi-feature
```

### 2. Desarrollar

- Añade código + tests
- Ejecuta `make test` frecuentemente
- Usa `make format` antes de commitear

### 3. Commitear

```bash
git add .
git commit -m "feat(raster): añade soporte para COG (Cloud Optimized GeoTIFF)"
```

### 4. Push y PR

```bash
git push origin feature/mi-feature
# Abre PR hacia develop en GitHub
```

## Tests

### Estructura

```python
# tests/test_raster.py
class TestRasterCalculator:
    def test_raster_calculator(self):
        # Arrange
        config = TransformerConfig(params={"expression": "B1 + B2"})
        calc = RasterCalculator(config)

        # Act
        result = calc.execute({"raster": sample_raster})

        # Assert
        assert result["raster"].bands == 1
        assert calc.status == "success"
```

### Fixtures compartidas

Definidas en `tests/conftest.py`:

- `sample_raster`: Dataset raster de 4 bandas, 50x50 píxeles
- `sample_config`: Configuración vacía de transformador

### Cobertura

```bash
make test-html
# Abre htmlcov/index.html en tu navegador
```

## Debug

### Backend

```bash
MAPPIPE_DEBUG=true python run.py
# Accede a http://localhost:5000 para ver traceback completo
```

### Frontend

Abre `web/index.html` directamente (no requiere build). Usa DevTools (F12) para debug.

### Docker

```bash
make docker-up
make docker-logs
# Para reiniciar un servicio:
docker-compose restart api
```

## Añadir un nuevo transformador

1. Crea la clase en `mappipe/raster/transforms.py` (o `mappipe/vector/` en el futuro)
2. Hereda de `TransformerBase`
3. Implementa `execute(self, inputs)`
4. Regístralo en `mappipe/api/server.py` → `TRANSFORMER_REGISTRY`
5. Añade su esquema en `web/js/properties.js` → `TRANSFORMER_SCHEMAS`
6. Añade tests en `tests/`
7. Actualiza `README.md` y `docs/api.md`

### Ejemplo mínimo

```python
from mappipe.core.pipeline import TransformerBase, TransformerConfig

class MyTransformer(TransformerBase):
    def execute(self, inputs):
        raster = inputs.get("raster")
        self.log_step("Procesando...")
        # ... tu lógica ...
        self.status = "success"
        return {"raster": raster}
```

## Recursos

- [Arquitectura](architecture.md)
- [API Reference](api.md)
- [Grafo de conocimiento](knowledge_graph.html)
