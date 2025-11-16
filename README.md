# Email Intelligence Agent

An AI-powered email assistant that helps you manage and analyze your emails intelligently.

## Project Structure

```
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── services/
│   │   └── workers/
│   ├── tests/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── api/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
├── docker-compose.yml
└── README.md
```

## Features

- **Email Processing**: Automatically process and analyze incoming emails
- **AI Analysis**: Use machine learning to categorize and prioritize emails
- **Google OAuth**: Secure authentication with Google accounts
- **Background Tasks**: Asynchronous processing with Celery and Redis
- **Modern UI**: React frontend with Vite for fast development
- **Containerized**: Docker support for easy deployment
- **REST API**: Well-documented API endpoints

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Node.js (for local development)
- Python 3.11+ (for local development)

### Development Setup

1. Clone the repository
2. Copy `.env.example` to `.env` and fill in the required values:
   ```bash
   cp .env.example .env
   ```
3. Start the services using Docker Compose:
   ```bash
   docker-compose up --build
   ```

### Local Development

#### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Services

- Backend API: http://localhost:8000
- Frontend: http://localhost:5173
- Database: postgresql://localhost:5432
- Redis: redis://localhost:6379

## Documentation

See the [documentation](docs/) for detailed information about:
- [API endpoints](docs/api/endpoints.md)
- [Architecture](docs/architecture/overview.md)
- [Development setup](docs/development/setup.md)
- [Deployment guide](docs/deployment/guide.md)

## Branch Structure

- `main` - Stable, production-ready code
- `dev` - Development integration branch
- `feature/*` - Feature branches

## Contributing

1. Create a feature branch from `dev`
2. Make your changes
3. Submit a PR to `dev`

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.