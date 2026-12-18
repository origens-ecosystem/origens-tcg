# ORIGENS TCG - Makefile
.PHONY: help dev up down restart logs test lint format migrate seed backup clean install

# Default target
help:
	@echo "ORIGENS TCG - Available commands:"
	@echo ""
	@echo "Development:"
	@echo "  make dev          Start development stack (docker-compose up -d)"
	@echo "  make up           Start all services"
	@echo "  make down         Stop all services"
	@echo "  make restart      Restart all services"
	@echo "  make logs         View logs (all services)"
	@echo "  make logs-backend View backend logs"
	@echo "  make logs-frontend View frontend logs"
	@echo "  make logs-pokeum  View pokeum logs"
	@echo ""
	@echo "Database:"
	@echo "  make migrate      Run database migrations"
	@echo "  make migrate-create Create new migration"
	@echo "  make seed         Seed database with sample data"
	@echo "  make backup       Backup database"
	@echo "  make restore      Restore database from backup"
	@echo ""
	@echo "Testing & Quality:"
	@echo "  make test         Run all tests"
	@echo "  make test-backend Run backend tests"
	@echo "  make test-frontend Run frontend tests"
	@echo "  make lint         Run all linters"
	@echo "  make format       Format code (black, prettier)"
	@echo "  make typecheck    Run type checking (mypy, tsc)"
	@echo ""
	@echo "Docker:"
	@echo "  make build        Build all Docker images"
	@echo "  make push         Push Docker images to registry"
	@echo ""
	@echo "Utilities:"
	@echo "  make install      Install all dependencies"
	@echo "  make clean        Clean build artifacts"
	@echo "  make shell-backend Open backend shell"
	@echo "  make shell-db     Open database shell"

# Docker Compose commands
up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

down-v:
	docker-compose down -v

logs:
	docker-compose logs -f

logs-backend:
	docker-compose logs -f backend

logs-frontend:
	docker-compose logs -f frontend

logs-pokeum:
	docker-compose logs -f pokeum

logs-db:
	docker-compose logs -f postgres

# Database
migrate:
	docker-compose exec backend alembic upgrade head

migrate-create:
	@read -p "Migration message: " msg; \
	docker-compose exec backend alembic revision --autogenerate -m "$$msg"

seed:
	docker-compose exec backend python -m app.scripts.seed

backup:
	@mkdir -p backups
	docker-compose exec postgres pg_dump -U $$POSTGRES_USER $$POSTGRES_DB > backups/backup_$$(date +%Y%m%d_%H%M%S).sql

restore:
	@read -p "Backup file: " file; \
	cat $$file | docker-compose exec -T postgres psql -U $$POSTGRES_USER $$POSTGRES_DB

# Testing
test:
	docker-compose exec backend pytest --cov=app --cov-report=term-missing
	docker-compose exec frontend npm run test -- --coverage

test-backend:
	docker-compose exec backend pytest --cov=app --cov-report=term-missing -v

test-frontend:
	docker-compose exec frontend npm run test -- --coverage

test-unit:
	docker-compose exec backend pytest tests/unit -v

test-integration:
	docker-compose exec backend pytest tests/integration -v

# Linting & Formatting
lint:
	docker-compose exec backend ruff check .
	docker-compose exec backend black --check .
	docker-compose exec backend mypy .
	docker-compose exec frontend npm run lint

format:
	docker-compose exec backend black .
	docker-compose exec backend ruff check --fix .
	docker-compose exec frontend npm run format

typecheck:
	docker-compose exec backend mypy .
	docker-compose exec frontend npm run typecheck

# Docker
build:
	docker-compose build

build-nocache:
	docker-compose build --no-cache

push:
	docker-compose push

# Utilities
install:
	docker-compose exec backend pip install -r requirements-dev.txt
	docker-compose exec frontend npm install

clean:
	docker-compose down -v --remove-orphans
	docker system prune -f

shell-backend:
	docker-compose exec backend bash

shell-frontend:
	docker-compose exec frontend sh

shell-db:
	docker-compose exec postgres psql -U $$POSTGRES_USER $$POSTGRES_DB

shell-redis:
	docker-compose exec redis redis-cli

# Development shortcuts
dev: up
	@echo "Development stack started!"
	@echo "Frontend: http://localhost:5500"
	@echo "Backend API: http://localhost:8001"
	@echo "API Docs: http://localhost:8001/docs"
	@echo "Pokeum Scanner: http://localhost:8000"

restart-backend:
	docker-compose restart backend

restart-frontend:
	docker-compose restart frontend

restart-pokeum:
	docker-compose restart pokeum

# Database shortcuts
migrate-status:
	docker-compose exec backend alembic current

migrate-history:
	docker-compose exec backend alembic history --verbose

migrate-downgrade:
	@read -p "Revision to downgrade to: " rev; \
	docker-compose exec backend alembic downgrade $$rev

# Backup with timestamp
backup-now:
	@mkdir -p backups
	docker-compose exec postgres pg_dump -U $$POSTGRES_USER $$POSTGRES_DB | gzip > backups/backup_$$(date +%Y%m%d_%H%M%S).sql.gz
	@echo "Backup saved to backups/backup_$$(date +%Y%m%d_%H%M%S).sql.gz"

# Quick restart everything
reset: down-v up
	@echo "Full reset complete!"