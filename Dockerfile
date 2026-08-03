FROM python:3.11-slim

WORKDIR /app

# Dependencias del sistema (GDAL, etc.)
RUN apt-get update && apt-get install -y \
    gcc \
    libgdal-dev \
    && rm -rf /var/lib/apt/lists/*

# Python deps
COPY requirements.txt pyproject.toml ./
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install -e ".[dev,geospatial]"

# Código fuente
COPY . .

EXPOSE 5000

CMD ["python", "run.py"]
