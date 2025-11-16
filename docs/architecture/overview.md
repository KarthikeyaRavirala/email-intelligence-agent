# Architecture Overview

## System Components

### Backend (FastAPI)
- REST API server built with FastAPI
- SQLAlchemy ORM for database interactions
- PostgreSQL as the primary database
- Redis for caching and task queues
- Celery for background task processing
- Google OAuth integration for authentication

### Frontend (React + Vite)
- Modern React application with Vite build tool
- Component-based architecture
- Responsive design
- API integration with backend services

### Database (PostgreSQL)
- Primary data storage
- User information
- Email metadata and content
- AI analysis results

### Caching & Task Queue (Redis)
- Session caching
- Background task queue
- Real-time features support

### Background Processing (Celery)
- Email processing tasks
- AI analysis jobs
- Notification sending

## Data Flow

1. User authenticates with Google OAuth
2. Emails are fetched from Gmail API
3. Emails are stored in PostgreSQL database
4. Background tasks process emails with AI models
5. Results are cached in Redis for fast retrieval
6. Frontend displays analyzed email data

## Deployment Architecture

### Development
- Docker Compose for local development
- Hot reloading for both frontend and backend
- Separate containers for each service

### Production
- Containerized deployment (Docker)
- Load balancer for traffic distribution
- Database replication for high availability
- CDN for static assets
- Monitoring and logging stack

## Security

- OAuth 2.0 for authentication
- HTTPS encryption
- Input validation and sanitization
- Rate limiting
- Secure secret management