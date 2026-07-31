#!/bin/bash
set -e

# Cambiar al directorio donde esta este script
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo "=========================================="
echo "  MapPipe - Arranque Rapido"
echo "=========================================="
echo ""
echo "Directorio actual: $(pwd)"
echo ""

# Verificar archivos necesarios
if [ ! -f "requirements.txt" ]; then
    echo "[ERROR] No se encontro requirements.txt"
    echo "Asegurate de ejecutar este script desde la carpeta donde descomprimiste MapPipe."
    exit 1
fi

if [ ! -f "main.py" ]; then
    echo "[ERROR] No se encontro main.py"
    echo "Asegurate de ejecutar este script desde la carpeta donde descomprimiste MapPipe."
    exit 1
fi

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 no esta instalado."
    echo "Instalalo con: sudo apt install python3 python3-venv (Ubuntu/Debian)"
    echo "               sudo dnf install python3 (Fedora)"
    echo "               brew install python3 (Mac)"
    exit 1
fi

# Verificar entorno virtual
if [ ! -d "venv" ]; then
    echo "[INFO] Creando entorno virtual..."
    python3 -m venv venv
fi

# Activar entorno virtual
source venv/bin/activate

# Instalar/actualizar dependencias
echo "[INFO] Instalando dependencias..."
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "  MapPipe listo!"
echo "  Abre tu navegador en:"
echo "  http://localhost:8000"
echo ""
echo "  Usuario demo: demo@demo.com"
echo "  Password:     demo123"
echo "=========================================="
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo ""

# Crear carpeta db si no existe
mkdir -p db

# Iniciar servidor
python main.py
