<<<<<<< HEAD
# Guía de Contribución a MapPipe

¡Gracias por tu interés en contribuir a MapPipe! Este documento te guiará para que tu contribución sea fluida y efectiva.

## 🚀 Cómo empezar

1. **Fork** el repositorio en GitHub
2. **Clona** tu fork localmente:
   ```bash
   git clone https://github.com/TU_USUARIO/mappipe.git
   cd mappipe
   ```
3. **Crea una rama** para tu contribución:
   ```bash
   git checkout -b feature/nombre-de-tu-feature
   ```

## 📝 Tipos de contribuciones

### 🐛 Reportar bugs
- Usa el template de **Bug Report** en Issues
- Incluye pasos para reproducir, comportamiento esperado vs actual, y capturas de pantalla si aplica
- Especifica tu entorno: SO, navegador, versión de Python

### 💡 Sugerir mejoras
- Abre un **Feature Request** en Issues
- Describe el problema que resuelve y la solución propuesta
- Si es posible, incluye mockups o ejemplos de uso

### 🔧 Contribuir código

#### Estilo de código
- Python: seguimos [PEP 8](https://peps.python.org/pep-0008/)
- JavaScript: usamos ESLint con configuración estándar
- Commits: usa [Conventional Commits](https://www.conventionalcommits.org/)
  - `feat:` nueva funcionalidad
  - `fix:` corrección de bug
  - `docs:` cambios en documentación
  - `refactor:` refactorización de código
  - `test:` tests

#### Antes de enviar un PR
1. Asegúrate de que el código funciona localmente
2. Si agregaste funcionalidad, actualiza el README
3. Si es un transformador nuevo, documenta sus parámetros

### 🧪 Tests
Actualmente estamos construyendo la suite de tests. Si contribuyes código, incluye tests cuando sea posible:
```bash
# Ejecutar tests (cuando estén disponibles)
pytest tests/
```

## 🏷️ Estructura de ramas

- `main`: código estable y versionado
- `develop`: integración de features antes de release
- `feature/*`: nuevas funcionalidades
- `bugfix/*`: correcciones de bugs
- `hotfix/*`: correcciones urgentes en producción

## 📋 Checklist del PR

- [ ] El código compila y ejecuta sin errores
- [ ] He probado los cambios localmente
- [ ] He actualizado la documentación si aplica
- [ ] Mi código sigue el estilo del proyecto
- [ ] He explicado qué problema resuelve y cómo

## 💬 Código de conducta

- Sé respetuoso y constructivo en todas las interacciones
- Acepta críticas constructivas con gracia
- Enfócate en lo que es mejor para la comunidad
- Muestra empatía hacia otros miembros

## 🙋 Preguntas

¿Tienes dudas? Abre un [Discussion](https://github.com/tuusuario/mappipe/discussions) o escribe un email.

¡Gracias por hacer MapPipe mejor! 🎉
=======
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
>>>>>>> 923915e (feat: release MapPipe v2.1.0)
