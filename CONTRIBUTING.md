# 🤝 Guía de contribución — MapPipe

¡Gracias por tu interés en contribuir a MapPipe! Este documento te guiará para que tu contribución sea fluida y consistente.

---

## 🚀 Cómo empezar

1. **Fork** el repositorio en GitHub.
2. **Clona** tu fork: `git clone https://github.com/TU_USUARIO/MapPipe.git`
3. **Crea una rama** desde `develop`:
   ```bash
   git checkout develop
   git checkout -b feature/nombre-descriptivo
   ```
4. **Instala** en modo desarrollo:
   ```bash
   pip install -e ".[dev]"
   ```

---

## 🌿 Flujo de ramas

```
main        ← releases estables (tags)
  ↑
develop     ← integración de features (PRs aquí)
  ↑
feature/*   ← tu trabajo
```

- Todo PR debe apuntar a `develop`.
- `main` solo recibe merge de `develop` cuando se hace un release.

---

## 📝 Conventional Commits

Usa el formato estándar para mensajes de commit:

```
<tipo>(<alcance>): <descripción>

[opcional: cuerpo]

[opcional: pie]
```

**Tipos:**

| Tipo | Uso |
|------|-----|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de bug |
| `docs` | Documentación |
| `style` | Formato, espacios, punto y coma (no afecta código) |
| `refactor` | Refactorización sin cambiar comportamiento |
| `test` | Tests nuevos o corregidos |
| `chore` | Tareas de mantenimiento (build, deps, CI) |

**Ejemplos:**

```bash
git commit -m "feat(raster): añade transformador RasterResample"
git commit -m "fix(ui): corrige drag-and-drop en Firefox"
git commit -m "docs(api): documenta endpoints de upload"
git commit -m "test(core): añade tests para BandSelector"
```

---

## 🧪 Tests

Todo PR debe incluir tests para el código nuevo o modificado.

```bash
# Ejecutar tests
pytest tests/ -v

# Con cobertura
pytest tests/ -v --cov=mappipe --cov-report=term-missing

# Un solo archivo
pytest tests/test_raster.py -v
```

**Mínimo requerido:** 5 tests pasando (actual), objetivo: >80% cobertura.

---

## 🎨 Estilo de código

- **Python:** PEP 8, docstrings en todas las funciones públicas.
- **JavaScript:** ES6+, sin punto y coma al final (consistencia del proyecto).
- **CSS:** BEM-like, variables CSS en `:root`.
- **Nombres:** `snake_case` en Python, `camelCase` en JS.

---

## 🐛 Reportar bugs

Usa [GitHub Issues](https://github.com/reyesluis4-png/MapPipe/issues) con el template de bug report. Incluye:

- Versión de MapPipe (`python -c "import mappipe; print(mappipe.__version__)"`)
- Pasos para reproducir
- Comportamiento esperado vs actual
- Logs o traceback (si aplica)
- Sistema operativo y navegador (si es UI)

---

## 💡 Proponer features

Abre un Issue con el label `enhancement` describiendo:

- Qué problema resuelve
- Cómo lo usarías
- Alternativas consideradas

---

## 🔒 Seguridad

Si descubres una vulnerabilidad, **no abras un Issue público**. Envía un email a los maintainers o usa GitHub Security Advisories.

---

## 🙏 Código de conducta

Este proyecto sigue el [Código de Conducta](CODE_OF_CONDUCT.md). Sé respetuoso, inclusivo y constructivo.

---

## 📚 Recursos útiles

- [Arquitectura del sistema](docs/architecture.md)
- [Guía de desarrollo](docs/development.md)
- [API Reference](docs/api.md)
- [Grafo de conocimiento](docs/knowledge_graph.html)

---

¡Gracias por hacer MapPipe mejor! 🗺️
