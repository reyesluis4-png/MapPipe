"""
MapPipe - Plataforma de transformacion de datos espaciales
Ejecutar: pip install -r requirements.txt && python main.py
"""
import os, json, uuid, sqlite3, hashlib, secrets, datetime
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from jose import jwt

DB_PATH = "db/mappipe.db"
SECRET_KEY = "mappipe-demo-secret-key-2026"
ALGORITHM = "HS256"

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('ascii'), 100000)
    return salt + pwdhash.hex()

def verify_password(password: str, stored: str) -> bool:
    salt = stored[:32]
    stored_hash = stored[32:]
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('ascii'), 100000)
    return pwdhash.hex() == stored_hash

def create_token(user_id: str) -> str:
    return jwt.encode(
        {"sub": user_id, "exp": datetime.datetime.utcnow() + datetime.timedelta(days=1)},
        SECRET_KEY, algorithm=ALGORITHM
    )

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            full_name TEXT,
            hashed_password TEXT NOT NULL,
            is_active INTEGER DEFAULT 1,
            created_at TEXT
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS pipelines (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            owner_id TEXT NOT NULL,
            config_json TEXT NOT NULL,
            status TEXT DEFAULT 'draft',
            created_at TEXT,
            updated_at TEXT
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS executions (
            id TEXT PRIMARY KEY,
            pipeline_id TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            logs TEXT,
            result_json TEXT,
            started_at TEXT,
            finished_at TEXT
        )
    """)

    demo_id = str(uuid.uuid4())
    demo_hash = hash_password("demo123")
    now = datetime.datetime.now().isoformat()

    c.execute("SELECT id FROM users WHERE email = ?", ("demo@demo.com",))
    if not c.fetchone():
        c.execute("""
            INSERT INTO users (id, email, full_name, hashed_password, is_active, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (demo_id, "demo@demo.com", "Usuario Demo", demo_hash, 1, now))

        pipeline_id = str(uuid.uuid4())
        demo_config = json.dumps({
            "nodes": [
                {"id": "reader1", "type": "reader", "label": "PostGIS Reader", "x": 100, "y": 150, "params": {"table": "red_nodos"}},
                {"id": "transform1", "type": "transform", "label": "Buffer 50m", "x": 350, "y": 150, "params": {"distance": 50}},
                {"id": "transform2", "type": "transform", "label": "Reproject CRS", "x": 600, "y": 150, "params": {"target_crs": "EPSG:4326"}},
                {"id": "writer1", "type": "writer", "label": "GeoJSON Writer", "x": 850, "y": 150, "params": {"path": "/output/red.geojson"}}
            ],
            "edges": [
                {"from": "reader1", "to": "transform1"},
                {"from": "transform1", "to": "transform2"},
                {"from": "transform2", "to": "writer1"}
            ]
        })
        c.execute("""
            INSERT INTO pipelines (id, name, description, owner_id, config_json, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (pipeline_id, "Red Electrica -> GeoJSON", "Pipeline demo: lectura de nodos electricos, buffer y exportacion", demo_id, demo_config, "active", now, now))

    conn.commit()
    conn.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs("db", exist_ok=True)
    os.makedirs("output", exist_ok=True)
    init_db()
    yield

app = FastAPI(title="MapPipe API", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Modelos
class UserLogin(BaseModel):
    email: str
    password: str

class PipelineCreate(BaseModel):
    name: str
    description: str = ""
    config: Dict[str, Any]

class WriteRequest(BaseModel):
    path: str
    format: str
    data: List[Dict[str, Any]]

# Auth simple
def create_token(user_id: str) -> str:
    return jwt.encode({"sub": user_id, "exp": datetime.datetime.utcnow() + datetime.timedelta(days=1)}, SECRET_KEY, algorithm=ALGORITHM)

@app.post("/api/auth/login")
def login(data: UserLogin):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE email = ?", (data.email,))
    user = c.fetchone()
    conn.close()
    if not user or not verify_password(data.password, user["hashed_password"]):
        raise HTTPException(status_code=400, detail="Credenciales invalidas")
    return {
        "access_token": create_token(user["id"]),
        "token_type": "bearer",
        "user": {"email": user["email"], "name": user["full_name"]}
    }

@app.get("/api/pipelines")
def list_pipelines():
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM pipelines ORDER BY created_at DESC")
    rows = c.fetchall()
    conn.close()
    return [{"id": r["id"], "name": r["name"], "description": r["description"],
             "status": r["status"], "created_at": r["created_at"]} for r in rows]

@app.post("/api/pipelines")
def create_pipeline(data: PipelineCreate):
    conn = get_db()
    c = conn.cursor()
    pid = str(uuid.uuid4())
    now = datetime.datetime.now().isoformat()
    c.execute("""
        INSERT INTO pipelines (id, name, description, owner_id, config_json, status, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (pid, data.name, data.description, "demo", json.dumps(data.config), "draft", now, now))
    conn.commit()
    conn.close()
    return {"id": pid, "status": "created"}

@app.get("/api/pipelines/{pid}")
def get_pipeline(pid: str):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM pipelines WHERE id = ?", (pid,))
    row = c.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"id": row["id"], "name": row["name"], "config": json.loads(row["config_json"])}

@app.post("/api/pipelines/{pid}/execute")
def execute_pipeline(pid: str):
    conn = get_db()
    c = conn.cursor()
    eid = str(uuid.uuid4())
    now = datetime.datetime.now().isoformat()
    c.execute("""
        INSERT INTO executions (id, pipeline_id, status, logs, started_at)
        VALUES (?, ?, ?, ?, ?)
    """, (eid, pid, "running", "Iniciando ejecucion...", now))
    conn.commit()
    conn.close()
    return {"execution_id": eid, "status": "running"}

@app.get("/api/executions/{eid}")
def get_execution(eid: str):
    conn = get_db()
    c = conn.cursor()
    c.execute("SELECT * FROM executions WHERE id = ?", (eid,))
    row = c.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="No encontrado")
    return {"id": row["id"], "pipeline_id": row["pipeline_id"], "status": row["status"], "logs": row["logs"]}

# ===================== WRITE ENDPOINT =====================
@app.post("/api/write")
def write_file(req: WriteRequest):
    """
    Escribe datos a un archivo en el servidor.
    Si la ruta es absoluta (C:/...), intenta escribir ahi.
    Si es relativa, escribe en la carpeta output/.
    """
    try:
        # Sanitizar y resolver ruta
        target_path = req.path.strip()

        # Si es ruta relativa o solo nombre, poner en carpeta output/
        if not os.path.isabs(target_path) and not target_path.startswith("/"):
            target_path = os.path.join("output", os.path.basename(target_path))

        # Crear directorios intermedios
        os.makedirs(os.path.dirname(os.path.abspath(target_path)), exist_ok=True)

        fmt = req.format.lower()

        if fmt == "geojson":
            geojson = {
                "type": "FeatureCollection",
                "features": []
            }
            for row in req.data:
                feature = {
                    "type": "Feature",
                    "properties": {k: v for k, v in row.items() if k not in ["lat", "lon", "latitude", "longitude", "x", "y"]},
                    "geometry": {
                        "type": "Point",
                        "coordinates": [
                            float(row.get("lon") or row.get("longitude") or row.get("x") or 0),
                            float(row.get("lat") or row.get("latitude") or row.get("y") or 0)
                        ]
                    }
                }
                geojson["features"].append(feature)
            with open(target_path, "w", encoding="utf-8") as f:
                json.dump(geojson, f, indent=2, ensure_ascii=False)

        elif fmt == "csv":
            import csv
            if req.data:
                fieldnames = list(req.data[0].keys())
                with open(target_path, "w", newline="", encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(req.data)

        elif fmt == "shp":
            # Por ahora escribir GeoJSON con extension .geojson
            # Shapefile requiere pyshp o fiona - para demo usamos geojson
            geojson_path = target_path.replace(".shp", ".geojson")
            geojson = {
                "type": "FeatureCollection",
                "features": []
            }
            for row in req.data:
                feature = {
                    "type": "Feature",
                    "properties": {k: v for k, v in row.items() if k not in ["lat", "lon", "latitude", "longitude"]},
                    "geometry": {
                        "type": "Point",
                        "coordinates": [
                            float(row.get("lon") or row.get("longitude") or 0),
                            float(row.get("lat") or row.get("latitude") or 0)
                        ]
                    }
                }
                geojson["features"].append(feature)
            with open(geojson_path, "w", encoding="utf-8") as f:
                json.dump(geojson, f, indent=2, ensure_ascii=False)
            target_path = geojson_path

        else:
            # Default JSON
            with open(target_path, "w", encoding="utf-8") as f:
                json.dump(req.data, f, indent=2, ensure_ascii=False)

        return {"success": True, "path": os.path.abspath(target_path), "records": len(req.data)}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def serve_app():
    return FileResponse("static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)