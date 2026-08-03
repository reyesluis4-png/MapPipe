"""MapPipe API Server — FastAPI/Flask híbrido para v2.1."""

import os
from flask import Flask, jsonify, request
from flask_cors import CORS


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
    # Vector (0 implementados)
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

    return app


if __name__ == '__main__':
    app = create_app()
    print("MapPipe API Server v2.1")
    print("http://localhost:5000")
    # FIX-08: debug configurable vía variable de entorno
    debug = os.environ.get("MAPPIPE_DEBUG", "false").lower() == "true"
    app.run(host='0.0.0.0', port=5000, debug=debug)
