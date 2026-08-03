#!/usr/bin/env python3
"""
Ejemplo: Cliente Python para la API REST de MapPipe
"""

import requests

BASE = "http://localhost:5000/api/v1"

# 1. Health check
r = requests.get(f"{BASE}/health")
print(f"Health: {r.json()}")

# 2. Listar transformadores
r = requests.get(f"{BASE}/transformers")
print(f"Transformadores: {r.json()}")

# 3. Crear pipeline
pipeline = {
    "name": "ndvi_demo",
    "nodes": [
        {"id": "read", "transformer": "Read GeoTIFF", "params": {"path": "/data/input.tif"}},
        {"id": "calc", "transformer": "Calculator", "params": {"expression": "(B4 - B3) / (B4 + B3)"}},
        {"id": "write", "transformer": "Write GeoTIFF", "params": {"path": "/data/ndvi.tif"}}
    ],
    "edges": [
        {"from": "read", "to": "calc"},
        {"from": "calc", "to": "write"}
    ]
}
r = requests.post(f"{BASE}/pipelines", json=pipeline)
print(f"Pipeline creado: {r.json()}")

# 4. Ejecutar pipeline
pipe_id = r.json()["id"]
r = requests.post(f"{BASE}/pipelines/{pipe_id}/execute")
print(f"Job encolado: {r.json()}")

# 5. Ver estado del job
job_id = r.json()["job_id"]
r = requests.get(f"{BASE}/jobs/{job_id}")
print(f"Estado del job: {r.json()}")
