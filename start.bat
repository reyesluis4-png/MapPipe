@echo off
chcp 65001 >nul

REM Cambiar al directorio donde esta este archivo .bat
cd /d "%~dp0"

echo ==========================================
echo   MapPipe - Arranque Rapido
echo ==========================================
echo.
echo Directorio actual: %cd%
echo.

REM Verificar que existen los archivos necesarios
if not exist "requirements.txt" (
    echo [ERROR] No se encontro requirements.txt
echo Asegurate de ejecutar este archivo desde la carpeta donde descomprimiste MapPipe.
    pause
    exit /b 1
)

if not exist "main.py" (
    echo [ERROR] No se encontro main.py
echo Asegurate de ejecutar este archivo desde la carpeta donde descomprimiste MapPipe.
    pause
    exit /b 1
)

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado o no esta en el PATH.
    echo Descargalo desde: https://python.org/downloads
echo Y marca la opcion "Add Python to PATH" durante la instalacion.
    pause
    exit /b 1
)

REM Verificar entorno virtual
if not exist "venv" (
    echo [INFO] Creando entorno virtual...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] No se pudo crear el entorno virtual.
        pause
        exit /b 1
    )
)

REM Activar entorno virtual
call venv\Scripts\activate.bat

REM Instalar/actualizar dependencias
echo [INFO] Instalando dependencias...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Fallo la instalacion de dependencias.
    echo Intenta ejecutar manualmente: pip install -r requirements.txt
    pause
    exit /b 1
)

echo.
echo ==========================================
echo   MapPipe listo!
echo   Abre tu navegador en:
echo   http://localhost:8000
echo.
echo   Usuario demo: demo@demo.com
echo   Password:     demo123
echo ==========================================
echo.
echo Presiona Ctrl+C para detener el servidor
echo.

REM Crear carpeta db si no existe
if not exist "db" mkdir db

REM Iniciar servidor
python main.py

pause
