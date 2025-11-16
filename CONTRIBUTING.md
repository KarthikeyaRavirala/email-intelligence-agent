# Contributing to Email Intelligence Agent

Thank you for your interest in contributing to the Email Intelligence Agent! This document outlines the guidelines and procedures for contributing to this project.

## Coding Standards

### Python (Backend)
- Follow PEP 8 style guide
- Use type hints for function parameters and return types
- Write docstrings for all public classes and functions
- Use Black for code formatting
- Maintain 80%+ test coverage

### JavaScript/JSX (Frontend)
- Follow Airbnb JavaScript Style Guide
- Use Prettier for code formatting
- Use ESLint for linting
- Write functional components with hooks
- Use PropTypes for type checking

## Commit Message Guidelines

We follow the Conventional Commits specification:

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

### Types:
- `feat`: A new feature
- `fix`: A bug fix
- `chore`: Routine tasks, maintenance, or tooling changes
- `docs`: Documentation changes
- `style`: Code style changes (formatting, missing semi-colons, etc.)
- `refactor`: Code refactoring without feature changes
- `perf`: Performance improvements
- `test`: Adding or modifying tests

### Examples:
```
feat(api): add user authentication endpoint
fix(frontend): resolve email display issue
chore(deps): update python dependencies
docs(readme): add installation instructions
```

## Branch Naming Convention

Use the following pattern:
```
<type>/<short-description>
```

Examples:
- `feature/oauth-integration`
- `bugfix/login-error`
- `hotfix/security-patch`
- `refactor/database-models`

## Pull Request Process

1. Fork the repository
2. Create a new branch from `dev`
3. Make your changes
4. Write tests for new functionality
5. Ensure all tests pass
6. Update documentation if needed
7. Submit a pull request to `dev` branch

## Code Review Process

All submissions require review. We use GitHub pull requests for this process.

### Review Criteria:
- Code quality and readability
- Test coverage
- Documentation updates
- Adherence to coding standards
- Performance considerations
- Security implications

## Testing

### Backend Testing
- Unit tests for business logic
- Integration tests for API endpoints
- Use pytest framework

### Frontend Testing
- Unit tests for components
- Integration tests for user flows
- Use Jest and React Testing Library

## Development Environment

See README.md for detailed setup instructions.

## Questions or Need Help?

Feel free to open an issue or contact the maintainers directly.