# 🚀 Guía de despliegue — MapPipe

## Docker Compose (recomendado)

El método más rápido para producción o desarrollo con dependencias completas.

```bash
# Clonar
git clone https://github.com/reyesluis4-png/MapPipe.git
cd MapPipe

# Levantar todo
docker-compose up -d

# Verificar
docker-compose ps
curl http://localhost:5000/api/v1/health
```

Servicios levantados:

| Servicio | Puerto | Descripción |
|----------|--------|-------------|
| API | 5000 | FastAPI/Flask |
| PostGIS | 5432 | Base de datos espacial |
| Redis | 6379 | Cola de tareas + cache |
| Worker | — | Celery workers (auto-escalable) |

## Variables de entorno

| Variable | Default | Descripción |
|----------|---------|-------------|
| `MAPPIPE_DEBUG` | `false` | Modo debug de Flask |
| `CELERY_BROKER_URL` | `redis://redis:6379/0` | URL del broker Redis |
| `DATABASE_URL` | `postgresql://mappipe:mappipe@db:5432/mappipe` | Conexión PostGIS |
| `MAPPIPE_STORAGE` | `/app/data` | Ruta de almacenamiento de archivos |

## Kubernetes (avanzado)

```yaml
# Ejemplo de deployment (simplificado)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: mappipe-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: mappipe-api
  template:
    spec:
      containers:
      - name: api
        image: reyesluis4-png/mappipe:latest
        ports:
        - containerPort: 5000
        env:
        - name: MAPPIPE_DEBUG
          value: "false"
```

## SSL / HTTPS

Recomendado: **Traefik** o **Nginx** como reverse proxy con Let's Encrypt.

```yaml
# docker-compose.override.yml para SSL
version: "3.9"
services:
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/ssl.conf:/etc/nginx/conf.d/default.conf
      - ./certbot:/etc/letsencrypt
```

## Monitoreo

- **API health:** `GET /api/v1/health`
- **Celery Flower:** `docker-compose exec worker flower --port=5555`
- **Logs:** `docker-compose logs -f api`

## Backup

```bash
# Backup PostGIS
docker-compose exec db pg_dump -U mappipe mappipe > backup_$(date +%F).sql

# Backup archivos
tar czf data_backup_$(date +%F).tar.gz ./data/
```

## Actualización

```bash
git pull origin main
docker-compose build
docker-compose up -d
```
