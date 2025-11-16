# Email Intelligence Agent - Backend

FastAPI backend for the Email Intelligence Agent.

## Features

- FastAPI REST API
- SQLAlchemy ORM
- PostgreSQL database
- Redis for caching and task queues
- Celery for background tasks
- Google OAuth integration
- Docker support

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables (see [.env.example](../.env.example))

3. Run the development server:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

- `GET /` - Root endpoint
- `GET /api/v1/health` - Health check
- `GET /api/v1/auth/google/login` - Google OAuth login
- `GET /api/v1/auth/google/callback` - Google OAuth callback
- `GET /api/v1/emails/{user_id}` - Get user emails
- `POST /api/v1/emails/process` - Process incoming email

## Database

The application uses PostgreSQL as its primary database. Tables are automatically created on startup.

## Background Tasks

Celery is used for background task processing. Tasks are queued in Redis and processed by worker processes.

## Testing

Run tests with pytest:
```bash
python -m pytest tests/ -v
```