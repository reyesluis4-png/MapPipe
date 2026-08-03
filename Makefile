.PHONY: help install test lint format run docker-build docker-up docker-down clean

help: ## Muestra esta ayuda
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Instala dependencias en modo desarrollo
	pip install -e ".[dev,geospatial]"

test: ## Ejecuta tests unitarios
	pytest tests/ -v --cov=mappipe --cov-report=term-missing

test-html: ## Ejecuta tests con reporte HTML de cobertura
	pytest tests/ -v --cov=mappipe --cov-report=html
	@echo "Reporte en: htmlcov/index.html"

lint: ## Verifica estilo de código (requiere black, isort, flake8)
	black --check mappipe/ tests/
	isort --check-only mappipe/ tests/
	flake8 mappipe/ tests/

format: ## Formatea código automáticamente
	black mappipe/ tests/
	isort mappipe/ tests/

run: ## Inicia servidor en modo desarrollo
	MAPPIPE_DEBUG=true python run.py

run-prod: ## Inicia servidor en modo producción
	python run.py

docker-build: ## Construye imagen Docker
	docker-compose build

docker-up: ## Levanta servicios con Docker Compose
	docker-compose up -d

docker-down: ## Detiene servicios Docker
	docker-compose down

docker-logs: ## Muestra logs de los servicios
	docker-compose logs -f

clean: ## Limpia archivos temporales
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache htmlcov .coverage dist build
