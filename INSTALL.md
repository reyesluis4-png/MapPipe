# Guia de Instalacion Rapida - MapPipe

## Requisitos

- **Python 3.10 o superior**
- **pip** (viene con Python)
- Navegador web moderno (Chrome, Firefox, Edge)

---

## Opcion 1: Arranque Automatico (Recomendada)

### Windows
1. Descomprime `mappipe_github.zip` en una carpeta
2. Doble clic en **`start.bat`**
3. Espera a que se instalen las dependencias (primera vez)
4. Abre tu navegador en **http://localhost:8000**
5. Ingresa con:
   - **Email:** `demo@demo.com`
   - **Password:** `demo123`

### Linux / Mac
1. Descomprime `mappipe_github.zip` en una carpeta
2. Abre terminal en esa carpeta y ejecuta:
   ```bash
   chmod +x start.sh
   ./start.sh
   ```
3. Espera a que se instalen las dependencias (primera vez)
4. Abre tu navegador en **http://localhost:8000**
5. Ingresa con:
   - **Email:** `demo@demo.com`
   - **Password:** `demo123`

---

## Opcion 2: Instalacion Manual

### Paso 1: Verificar Python
```bash
python --version        # Windows
python3 --version       # Linux/Mac
```
Debe mostrar 3.10 o superior.

### Paso 2: Crear entorno virtual (recomendado)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 4: Crear carpeta de base de datos
```bash
mkdir db        # Linux/Mac
mkdir db        # Windows (cmd)
```

### Paso 5: Ejecutar
```bash
python main.py
```

### Paso 6: Abrir navegador
Ve a **http://localhost:8000**

---

## Solucion de Problemas

### "python no se reconoce como comando"
- **Windows:** Instala Python desde https://python.org y marca "Add Python to PATH"
- **Linux:** `sudo apt install python3 python3-venv python3-pip`
- **Mac:** `brew install python3`

### "No se puede activar el entorno virtual"
- **Windows PowerShell:** Ejecuta `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Luego intenta de nuevo

### "Error al instalar dependencias"
```bash
# Actualiza pip primero
pip install --upgrade pip

# Luego instala de nuevo
pip install -r requirements.txt
```

### "Puerto 8000 en uso"
Edita `main.py` y cambia la ultima linea:
```python
uvicorn.run(app, host="0.0.0.0", port=8001)  # Cambia 8000 por 8001
```

### "No carga el frontend"
Asegurate de que la carpeta `static/` este al mismo nivel que `main.py`:
```
mappipe/
├── main.py
└── static/
    └── index.html
```

---

## Credenciales Demo

| Campo | Valor |
|-------|-------|
| Email | `demo@demo.com` |
| Password | `demo123` |

El usuario demo y el pipeline de ejemplo se crean **automaticamente** la primera vez que ejecutas el servidor.

---

## Detener el Servidor

Presiona **Ctrl+C** en la terminal donde corre el servidor.

Para salir del entorno virtual:
```bash
deactivate
```
