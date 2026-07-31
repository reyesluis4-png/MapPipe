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
