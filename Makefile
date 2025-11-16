# Makefile for Email Intelligence Agent

# Variables
DOCKER_COMPOSE = docker-compose
BACKEND_DIR = backend
FRONTEND_DIR = frontend

# Help target
.PHONY: help
help:
	@echo "Email Intelligence Agent - Makefile Commands"
	@echo ""
	@echo "Setup:"
	@echo "  setup            Install all dependencies"
	@echo "  setup-backend    Install backend dependencies"
	@echo "  setup-frontend   Install frontend dependencies"
	@echo ""
	@echo "Development:"
	@echo "  dev              Start development servers"
	@echo "  dev-backend      Start backend development server"
	@echo "  dev-frontend     Start frontend development server"
	@echo ""
	@echo "Docker:"
	@echo "  docker-up        Start all services with Docker"
	@echo "  docker-down      Stop all Docker services"
	@echo "  docker-build     Build Docker images"
	@echo ""
	@echo "Testing:"
	@echo "  test             Run all tests"
	@echo "  test-backend     Run backend tests"
	@echo "  test-frontend    Run frontend tests"
	@echo ""
	@echo "Database:"
	@echo "  db-init          Initialize database"
	@echo ""
	@echo "Linting:"
	@echo "  lint             Run linters for both frontend and backend"
	@echo "  lint-backend     Run backend linters"
	@echo "  lint-frontend    Run frontend linters"
	@echo ""
	@echo "Cleaning:"
	@echo "  clean            Remove temporary files"
	@echo "  clean-pyc        Remove Python cache files"

# Setup targets
.PHONY: setup
setup: setup-backend setup-frontend

.PHONY: setup-backend
setup-backend:
	@echo "Setting up backend dependencies..."
	cd $(BACKEND_DIR) && pip install -r requirements.txt

.PHONY: setup-frontend
setup-frontend:
	@echo "Setting up frontend dependencies..."
	cd $(FRONTEND_DIR) && npm install

# Development targets
.PHONY: dev
dev:
	@echo "Starting development servers..."
	@echo "Backend: http://localhost:8000"
	@echo "Frontend: http://localhost:5173"
	@echo ""
	@echo "Run 'make dev-backend' in one terminal and 'make dev-frontend' in another."
	@echo "Or use Docker with 'make docker-up'."

.PHONY: dev-backend
dev-backend:
	@echo "Starting backend development server..."
	cd $(BACKEND_DIR) && uvicorn main:app --reload

.PHONY: dev-frontend
dev-frontend:
	@echo "Starting frontend development server..."
	cd $(FRONTEND_DIR) && npm run dev

# Docker targets
.PHONY: docker-up
docker-up:
	@echo "Starting services with Docker Compose..."
	$(DOCKER_COMPOSE) up --build

.PHONY: docker-down
docker-down:
	@echo "Stopping Docker services..."
	$(DOCKER_COMPOSE) down

.PHONY: docker-build
docker-build:
	@echo "Building Docker images..."
	$(DOCKER_COMPOSE) build

# Testing targets
.PHONY: test
test: test-backend test-frontend

.PHONY: test-backend
test-backend:
	@echo "Running backend tests..."
	cd $(BACKEND_DIR) && python -m pytest tests/ -v

.PHONY: test-frontend
test-frontend:
	@echo "Running frontend tests..."
	cd $(FRONTEND_DIR) && npm run test

# Database targets
.PHONY: db-init
db-init:
	@echo "Initializing database..."
	cd $(BACKEND_DIR) && python -c "from app.core.init_db import init_db; init_db()"

# Linting targets
.PHONY: lint
lint: lint-backend lint-frontend

.PHONY: lint-backend
lint-backend:
	@echo "Running backend linters..."
	cd $(BACKEND_DIR) && flake8 . || echo "Install flake8 with 'pip install flake8'"

.PHONY: lint-frontend
lint-frontend:
	@echo "Running frontend linters..."
	cd $(FRONTEND_DIR) && npm run lint

# Cleaning targets
.PHONY: clean
clean: clean-pyc
	@echo "Removing temporary files..."
	rm -rf **/__pycache__
	rm -rf **/*.pyc
	rm -rf **/*.pyo
	rm -rf **/*.pyd
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov
	rm -rf frontend/node_modules
	rm -rf frontend/dist

.PHONY: clean-pyc
clean-pyc:
	@echo "Removing Python cache files..."
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -type d -exec rm -rf {} +