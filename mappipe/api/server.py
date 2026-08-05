"""MapPipe API Server — FastAPI/Flask híbrido para v2.1."""

import os
from flask import Flask, jsonify, request
from flask_cors import CORS

# Importar el inspector de esquemas
from mappipe.core.schema_inspector import inspect_dataset, schema_to_dict


# Registro de transformadores disponibles
TRANSFORMER_REGISTRY = [
    # Raster (15)
    {"name": "Read GeoTIFF", "category": "raster", "type": "reader"},
    {"name": "Write GeoTIFF", "category": "raster", "type": "writer"},
    {"name": "Reproject", "category": "raster", "type": "processor"},
    {"name": "Clip", "category": "raster", "type": "processor"},
    {"name": "Merge", "category": "raster", "type": "processor"},
    {"name": "Calculator", "category": "raster", "type": "processor"},
    {"name": "Band Selector", "category": "raster", "type": "processor"},
    {"name": "Contour", "category": "raster", "type": "processor"},
    {"name": "Hillshade", "category": "raster", "type": "processor"},
    {"name": "NDVI", "category": "raster", "type": "processor"},
    {"name": "Warp", "category": "raster", "type": "processor"},
    {"name": "Translate", "category": "raster", "type": "processor"},
    {"name": "Build VRT", "category": "raster", "type": "processor"},
    {"name": "Resample", "category": "raster", "type": "processor"},
    {"name": "Stats", "category": "raster", "type": "processor"},
    # Vector
    {"name": "Read Shapefile", "category": "vector", "type": "reader"},
    {"name": "Read GeoJSON", "category": "vector", "type": "reader"},
    {"name": "Read CSV", "category": "vector", "type": "reader"},
    {"name": "Read Excel", "category": "vector", "type": "reader"},
    {"name": "Write Shapefile", "category": "vector", "type": "writer"},
    {"name": "Buffer", "category": "vector", "type": "processor"},
    {"name": "Clip", "category": "vector", "type": "processor"},
    {"name": "Dissolve", "category": "vector", "type": "processor"},
    # Smallworld (0 implementados)
]


def create_app():
    app = Flask(__name__)
    CORS(app)

    @app.route("/api/v1/health", methods=["GET"])
    def health():
        return jsonify({
            "status": "ok",
            "version": "2.1.0",
            "transformers": len(TRANSFORMER_REGISTRY)
        })

    @app.route("/api/v1/transformers", methods=["GET"])
    def list_transformers():
        categories = {}
        for t in TRANSFORMER_REGISTRY:
            cat = t["category"]
            if cat not in categories:
                categories[cat] = {"id": cat, "label": cat.capitalize(), "items": []}
            categories[cat]["items"].append(t["name"])
        return jsonify({"categories": list(categories.values())})

    @app.route("/api/v1/pipelines", methods=["GET", "POST"])
    def pipelines():
        if request.method == "GET":
            return jsonify({"pipelines": []})
        data = request.get_json()
        return jsonify({"id": "pipe-new", "name": data.get("name"), "status": "created"}), 201

    @app.route("/api/v1/pipelines/<pipe_id>/execute", methods=["POST"])
    def execute_pipeline(pipe_id):
        return jsonify({"job_id": f"job-{pipe_id}", "status": "queued"})

    @app.route("/api/v1/jobs/<job_id>", methods=["GET"])
    def job_status(job_id):
        return jsonify({"id": job_id, "status": "completed", "progress": 100})

    @app.route("/api/v1/upload", methods=["POST"])
    def upload():
        if "file" not in request.files:
            return jsonify({"error": "No file"}), 400
        f = request.files["file"]
        return jsonify({"filename": f.filename, "size": len(f.read())})

    # ── NUEVO ENDPOINT: Schema Inspector ────────────────────────
    @app.route("/api/v1/schema/inspect", methods=["POST"])
    def inspect_schema():
        """
        Inspecciona un archivo subido y devuelve su esquema (campos, tipos, geometría).
        Similar al comportamiento de FME al seleccionar un reader.
        """
        if "file" not in request.files:
            return jsonify({"error": "No file provided"}), 400
        
        file = request.files["file"]
        if not file.filename:
            return jsonify({"error": "Empty filename"}), 400
        
        # Guardar temporalmente el archivo
        import tempfile
        import shutil
        
        temp_dir = tempfile.mkdtemp()
        temp_path = os.path.join(temp_dir, file.filename)
        
        try:
            file.save(temp_path)
            
            # Si es un Shapefile, necesitamos también los archivos .shx, .dbf, .prj
            if file.filename.lower().endswith('.shp'):
                # Buscar archivos relacionados en la misma petición
                base_name = os.path.splitext(file.filename)[0]
                for ext in ['.shx', '.dbf', '.prj']:
                    related_filename = base_name + ext
                    if related_filename in request.files:
                        related_file = request.files[related_filename]
                        related_path = os.path.join(temp_dir, related_filename)
                        related_file.save(related_path)
            
            # Inspeccionar el dataset
            schema = inspect_dataset(temp_path)
            result = schema_to_dict(schema)
            
            return jsonify(result)
        
        finally:
            # Limpiar archivo temporal
            shutil.rmtree(temp_dir, ignore_errors=True)

    @app.route("/api/v1/schema/inspect-path", methods=["POST"])
    def inspect_schema_by_path():
        """
        Inspecciona un archivo por ruta absoluta (para archivos ya subidos).
        Útil cuando el usuario selecciona un archivo del servidor.
        """
        data = request.get_json()
        filepath = data.get("filepath")
        
        if not filepath:
            return jsonify({"error": "No filepath provided"}), 400
        
        if not os.path.exists(filepath):
            return jsonify({"error": f"File not found: {filepath}"}), 404
        
        schema = inspect_dataset(filepath)
        result = schema_to_dict(schema)
        
        return jsonify(result)

    return app


if __name__ == '__main__':
    app = create_app()
    print("MapPipe API Server v2.1")
    print("http://localhost:5000")
    # FIX-08: debug configurable vía variable de entorno
    debug = os.environ.get("MAPPIPE_DEBUG", "false").lower() == "true"
    app.run(host='0.0.0.0', port=5000, debug=debug)
