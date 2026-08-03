#!/usr/bin/env python3
"""
MapPipe v2.1 — Script de aplicación automática de correcciones
Auditoría: consistencia-v2.1 | 11 fixes
Uso: python apply_fixes.py [ruta_al_repositorio]
"""

import sys
from pathlib import Path

REPO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")

fixes_applied = []
fixes_failed = []

def find_replace(filepath, before, after, fix_id):
    fpath = REPO / filepath
    if not fpath.exists():
        fixes_failed.append((fix_id, filepath, "Archivo no encontrado"))
        return False
    content = fpath.read_text(encoding="utf-8")
    if before not in content:
        fixes_failed.append((fix_id, filepath, "Bloque ANTES no encontrado"))
        return False
    new_content = content.replace(before, after, 1)
    fpath.write_text(new_content, encoding="utf-8")
    fixes_applied.append((fix_id, filepath))
    return True

# FIX-01: NameError en test_raster.py
find_replace("tests/test_raster.py",
    '    assert result["raster"].bands == 1\n    assert selector.status == "success"',
    '    assert result["raster"].bands == 1\n    assert calc.status == "success"',
    "FIX-01")

# FIX-02: CI en PR hacia develop
find_replace(".github/workflows/ci.yml",
    "pull_request:\n    branches: [ main ]",
    "pull_request:\n    branches: [ main, develop ]",
    "FIX-02")

# FIX-03a: Flag soon en item vector
find_replace("web/js/sidebar.js",
    "{ name: 'Read Shapefile', desc: 'Lee archivos .shp', icon: '📁', iconClass: 'icon-reader' }",
    "{ name: 'Read Shapefile', desc: 'Lee archivos .shp', icon: '📁', iconClass: 'icon-reader', soon: true }",
    "FIX-03a")

# FIX-03b: Template visual con soon
find_replace("web/js/sidebar.js",
    '<div class="transformer-item" draggable="true" data-transformer="${item.name}">\n                <div class="transformer-icon ${item.iconClass}">${item.icon}</div>\n                <div class="transformer-info">\n                  <span class="transformer-name">${item.name}</span>\n                  <span class="transformer-desc">${item.desc}</span>\n                </div>\n              </div>',
    '<div class="transformer-item ${item.soon ? 'soon' : ''}" draggable="${item.soon ? 'false' : 'true'}" data-transformer="${item.name}" title="${item.soon ? 'Próximamente — aún no implementado' : ''}">\n                <div class="transformer-icon ${item.iconClass}">${item.icon}</div>\n                <div class="transformer-info">\n                  <span class="transformer-name">${item.name}${item.soon ? ' 🔒' : ''}</span>\n                  <span class="transformer-desc">${item.soon ? 'Próximamente' : item.desc}</span>\n                </div>\n              </div>',
    "FIX-03b")

# FIX-03c: Ignorar drag en items soon
find_replace("web/js/sidebar.js",
    "item.addEventListener('dragstart', e => {\n      e.dataTransfer.setData('text/plain', item.dataset.transformer);",
    "item.addEventListener('dragstart', e => {\n      if (item.classList.contains('soon')) { e.preventDefault(); return; }\n      e.dataTransfer.setData('text/plain', item.dataset.transformer);",
    "FIX-03c")

# FIX-03d: CSS para items bloqueados
find_replace("web/css/mappipe.css",
    ".transformer-item:hover {",
    ".transformer-item.soon { opacity:.45; cursor:not-allowed; }\n\n.transformer-item:hover {",
    "FIX-03d")

# FIX-04: import os en transforms.py
find_replace("mappipe/raster/transforms.py",
    '"""\nMapPipe Raster - Transformaciones\n"""\n\nimport numpy as np',
    '"""\nMapPipe Raster - Transformaciones\n"""\n\nimport os\nimport numpy as np',
    "FIX-04")

# FIX-05: Entry point main() en run.py
find_replace("run.py",
    "if __name__ == '__main__':\n    app = create_app()\n    print("=" * 60)\n    print("🗺️  MapPipe v2.1 - ETL Espacial Open Source")\n    print("=" * 60)\n    print("Servidor API: http://localhost:5000")\n    print("Interfaz:    Abre web/index.html en tu navegador")\n    print("=" * 60)\n    app.run(host='0.0.0.0', port=5000, debug=True)",
    "def main():\n    app = create_app()\n    print("=" * 60)\n    print("🗺️  MapPipe v2.1 - ETL Espacial Open Source")\n    print("=" * 60)\n    print("Servidor API: http://localhost:5000")\n    print("Interfaz:    Abre web/index.html en tu navegador")\n    print("=" * 60)\n    debug = os.environ.get("MAPPIPE_DEBUG", "false").lower() == "true"\n    app.run(host="0.0.0.0", port=5000, debug=debug)\n\n\nif __name__ == '__main__':\n    main()",
    "FIX-05")

# FIX-06a: Reemplazar eval() por _safe_eval()
find_replace("mappipe/raster/transforms.py",
    "result_data = eval(expression, {\"__builtins__\": {}}, local_vars)",
    "result_data = self._safe_eval(expression, local_vars)",
    "FIX-06a")

# FIX-06b: Añadir método _safe_eval a RasterCalculator
find_replace("mappipe/raster/transforms.py",
    '        return {"raster": result_raster}',
    '        return {"raster": result_raster}\n\n    @staticmethod\n    def _safe_eval(expression, variables):\n        """Evalúa una expresión aritmética de bandas sin eval().\n        Solo permite números, nombres de banda (B1, B2, …) y + - * / ** ( )."""\n        import ast, operator\n        ops = {\n            ast.Add: operator.add, ast.Sub: operator.sub,\n            ast.Mult: operator.mul, ast.Div: operator.truediv,\n            ast.Pow: operator.pow, ast.USub: operator.neg, ast.UAdd: operator.pos,\n        }\n\n        def _eval(node):\n            if isinstance(node, ast.Expression):\n                return _eval(node.body)\n            if isinstance(node, ast.BinOp) and type(node.op) in ops:\n                return ops[type(node.op)](_eval(node.left), _eval(node.right))\n            if isinstance(node, ast.UnaryOp) and type(node.op) in ops:\n                return ops[type(node.op)](_eval(node.operand))\n            if isinstance(node, ast.Num):          # py<3.8\n                return node.n\n            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):\n                return node.value\n            if isinstance(node, ast.Name) and node.id in variables:\n                return variables[node.id]\n            raise ValueError(f"Expresión no permitida: {ast.dump(node)}")\n\n        return _eval(ast.parse(expression, mode="eval"))',
    "FIX-06b")

# FIX-07a: Conteo raster en README
find_replace("README.md", "### Raster (13 transformadores)", "### Raster (15 transformadores)", "FIX-07a")

# FIX-07b: Conteo en docs/api.md
find_replace("docs/api.md", '"transformers": 16', '"transformers": 15', "FIX-07b")

# FIX-08: Flask debug configurable en server.py
find_replace("mappipe/api/server.py",
    "app.run(host='0.0.0.0', port=5000, debug=True)",
    "debug = os.environ.get(\"MAPPIPE_DEBUG\", \"false\").lower() == \"true\"\n    app.run(host='0.0.0.0', port=5000, debug=debug)",
    "FIX-08")

# FIX-09: Quitar imagen rota del README
find_replace("README.md",
    "## 📸 Captura de pantalla\n\n![MapPipe Interface](docs/screenshot.png)\n\n---",
    "---",
    "FIX-09")

# FIX-10: pytest fuera de runtime
find_replace("requirements.txt",
    "# Development\npytest>=7.0.0\npytest-cov>=3.0.0",
    "# Development (instalar con: pip install -e \".[dev]\")\n# pytest>=7.0.0\n# pytest-cov>=3.0.0",
    "FIX-10")

# FIX-11: Evitar mutación in-place en BandSelector
find_replace("mappipe/raster/transforms.py",
    "        self.log_step(f\"Seleccionando bandas: {bands}\")\n        if raster.data is not None:\n            raster.data = raster.data[np.array(bands) - 1]\n            raster.bands = len(bands)\n\n        self.status = \"success\"\n        return {\"raster\": raster}",
    "        self.log_step(f\"Seleccionando bandas: {bands}\")\n        if raster.data is not None:\n            import dataclasses\n            new_data = raster.data[np.array(bands) - 1]\n            raster = dataclasses.replace(raster, data=new_data, bands=len(bands))\n\n        self.status = \"success\"\n        return {\"raster\": raster}",
    "FIX-11")

print("=" * 60)
print("🛠️  MapPipe v2.1 — Resultado de aplicación de fixes")
print("=" * 60)
print(f"\n✅ Fixes aplicados correctamente: {len(fixes_applied)}")
for fid, fpath in fixes_applied:
    print(f"   {fid}  →  {fpath}")
if fixes_failed:
    print(f"\n⚠️  Fixes con problemas: {len(fixes_failed)}")
    for fid, fpath, reason in fixes_failed:
        print(f"   {fid}  →  {fpath}  |  {reason}")
else:
    print("\n🎉 Todos los fixes se aplicaron sin errores.")
print("\n" + "=" * 60)
print("Próximos pasos:")
print("  1. pytest tests/ -v")
print("  2. python -c \"import mappipe; print('imports OK')\"")
print("  3. MAPPIPE_DEBUG=true python run.py")
print("=" * 60)