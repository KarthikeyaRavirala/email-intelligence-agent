# Development Setup

## Prerequisites

- Python 3.11+
- Node.js 18+
- Docker and Docker Compose
- Git
- PostgreSQL client (psql)
- Redis client (redis-cli)

## Repository Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd email-intelligence-agent
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## Local Development Setup

### Backend Setup

1. Create a virtual environment:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run database migrations:
   ```bash
   python -c "from app.core.init_db import init_db; init_db()"
   ```

4. Start the development server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```

2. Start the development server:
   ```bash
   npm run dev
   ```

## Docker Development Setup

1. Build and start all services:
   ```bash
   docker-compose up --build
   ```

2. Access the services:
   - Backend API: http://localhost:8000
   - Frontend: http://localhost:5173
   - Database: postgresql://localhost:5432
   - Redis: redis://localhost:6379

## Development Workflow

### Branching Strategy

- `main` - Production-ready code
- `dev` - Development integration branch
- `feature/*` - Feature branches
- `bugfix/*` - Bug fix branches
- `hotfix/*` - Hotfix branches

### Making Changes

1. Create a feature branch from `dev`:
   ```bash
   git checkout dev
   git pull origin dev
   git checkout -b feature/your-feature-name
   ```

2. Make your changes

3. Run tests:
   ```bash
   # Backend tests
   cd backend
   python -m pytest tests/ -v
   
   # Frontend tests
   cd frontend
   npm run test
   ```

4. Commit your changes following Conventional Commits:
   ```bash
   git add .
   git commit -m "feat: add new feature"
   ```

5. Push and create a pull request to `dev`

## Code Quality

### Backend

- Follow PEP 8 style guide
- Use type hints
- Write docstrings for public functions
- Maintain 80%+ test coverage

### Frontend

- Follow Airbnb JavaScript Style Guide
- Use functional components with hooks
- Write tests for components
- Use PropTypes for type checking

## Testing

### Backend Testing

Run tests with pytest:
```bash
cd backend
python -m pytest tests/ -v
```

### Frontend Testing

Run tests with Vitest:
```bash
cd frontend
npm run test
```

## Database Management

### Connecting to PostgreSQL

```bash
psql -h localhost -p 5432 -U user -d email_ai
```

### Database Migrations

Database schema is managed through SQLAlchemy models. To update the schema:

1. Modify the model files in `backend/app/models/`
2. Run the initialization script:
   ```bash
   cd backend
   python -c "from app.core.init_db import init_db; init_db()"
   ```

## Background Tasks

### Running Celery Worker

```bash
cd backend
celery -A app.workers.celery_worker worker --loglevel=info
```

### Monitoring Tasks

Use Flower for monitoring Celery tasks:
```bash
pip install flower
celery -A app.workers.celery_worker flower
```