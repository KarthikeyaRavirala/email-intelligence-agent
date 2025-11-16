# Deployment Guide

## Production Deployment

### Prerequisites

- Docker and Docker Compose
- Domain name and SSL certificate
- Cloud provider account (AWS, GCP, Azure, etc.)
- SMTP server for email notifications (optional)

### Environment Configuration

1. Create a production `.env` file:
   ```bash
   cp .env.example .env.production
   # Edit with production values
   ```

2. Key environment variables:
   - `ENVIRONMENT=production`
   - `DATABASE_URL` - Production database connection string
   - `REDIS_URL` - Production Redis connection string
   - `GOOGLE_CLIENT_ID` - Production Google OAuth client ID
   - `GOOGLE_CLIENT_SECRET` - Production Google OAuth client secret
   - `JWT_SECRET` - Strong secret key for JWT tokens

### Docker Deployment

1. Build and push Docker images:
   ```bash
   docker-compose build
   docker tag email-intelligence-agent_backend your-registry/backend:latest
   docker tag email-intelligence-agent_frontend your-registry/frontend:latest
   docker push your-registry/backend:latest
   docker push your-registry/frontend:latest
   ```

2. Deploy to production server:
   ```bash
   # Copy docker-compose.yml and .env.production to server
   scp docker-compose.yml .env.production user@server:/path/to/deployment/
   
   # On the server
   cd /path/to/deployment
   docker-compose up -d
   ```

### Kubernetes Deployment (Optional)

1. Create Kubernetes manifests:
   ```yaml
   # deployment.yaml
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: email-intelligence-backend
   spec:
     replicas: 3
     selector:
       matchLabels:
         app: email-intelligence-backend
     template:
       metadata:
         labels:
           app: email-intelligence-backend
       spec:
         containers:
         - name: backend
           image: your-registry/backend:latest
           ports:
           - containerPort: 8000
           envFrom:
           - secretRef:
               name: email-intelligence-secrets
   ```

2. Deploy to Kubernetes cluster:
   ```bash
   kubectl apply -f deployment.yaml
   kubectl apply -f service.yaml
   kubectl apply -f ingress.yaml
   ```

## Database Deployment

### PostgreSQL

1. Set up a production PostgreSQL database:
   - Use a managed service (AWS RDS, Google Cloud SQL, etc.)
   - Or deploy your own PostgreSQL instance

2. Configure connection pooling:
   - Use PgBouncer for connection pooling
   - Set appropriate connection limits

3. Set up backups:
   - Enable automated backups
   - Test restore procedures regularly

### Redis

1. Set up a production Redis instance:
   - Use a managed service (AWS ElastiCache, Google Cloud Memorystore, etc.)
   - Or deploy your own Redis cluster

2. Configure persistence:
   - Enable RDB snapshots
   - Set up AOF logging

## SSL/TLS Configuration

### Using Let's Encrypt

1. Install Certbot:
   ```bash
   sudo apt-get install certbot
   ```

2. Obtain SSL certificate:
   ```bash
   sudo certbot certonly --standalone -d yourdomain.com
   ```

3. Configure reverse proxy (Nginx) to use SSL:
   ```nginx
   server {
       listen 443 ssl;
       server_name yourdomain.com;
       
       ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
       ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
       
       location / {
           proxy_pass http://localhost:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

## Monitoring and Logging

### Backend Monitoring

1. Set up application monitoring:
   - Use Sentry for error tracking
   - Implement custom metrics with Prometheus
   - Set up health check endpoints

2. Configure logging:
   ```python
   # In production configuration
   LOGGING = {
       'version': 1,
       'disable_existing_loggers': False,
       'handlers': {
           'file': {
               'level': 'INFO',
               'class': 'logging.FileHandler',
               'filename': '/var/log/backend.log',
           },
       },
       'loggers': {
           'backend': {
               'handlers': ['file'],
               'level': 'INFO',
           },
       },
   }
   ```

### Frontend Monitoring

1. Set up error tracking:
   - Use Sentry for frontend error tracking
   - Implement custom error boundaries in React

2. Performance monitoring:
   - Use Web Vitals for performance metrics
   - Implement Core Web Vitals tracking

## Scaling

### Horizontal Scaling

1. Backend:
   - Run multiple instances behind a load balancer
   - Use sticky sessions if needed for WebSocket connections
   - Scale database connections appropriately

2. Frontend:
   - Serve static files through a CDN
   - Use service workers for caching
   - Implement code splitting

### Database Scaling

1. Read replicas:
   - Set up read replicas for scaling read operations
   - Route read queries to replicas

2. Connection pooling:
   - Use PgBouncer for connection pooling
   - Configure appropriate pool sizes

## Backup and Disaster Recovery

### Database Backups

1. Automated backups:
   - Enable automated daily backups
   - Set retention policies (e.g., 30 days)

2. Point-in-time recovery:
   - Enable WAL archiving
   - Test recovery procedures regularly

### File Backups

1. Static assets:
   - Store in cloud storage (S3, Google Cloud Storage)
   - Enable versioning

2. Configuration backups:
   - Store configuration files in version control
   - Use secrets management (HashiCorp Vault, AWS Secrets Manager)

## Security Considerations

### Network Security

1. Firewall rules:
   - Restrict database access to application servers only
   - Limit SSH access to specific IP ranges

2. DDoS protection:
   - Use cloud provider DDoS protection services
   - Implement rate limiting

### Application Security

1. Input validation:
   - Validate all user inputs
   - Sanitize output to prevent XSS

2. Authentication:
   - Use secure password hashing (bcrypt)
   - Implement proper session management
   - Use JWT with short expiration times

3. API security:
   - Implement rate limiting
   - Use API keys for third-party integrations
   - Validate CORS policies

## Maintenance

### Regular Updates

1. Dependency updates:
   - Schedule regular dependency updates
   - Test updates in staging environment first

2. Security patches:
   - Monitor security advisories
   - Apply critical security patches immediately

### Performance Tuning

1. Database optimization:
   - Monitor slow queries
   - Add appropriate indexes
   - Analyze query execution plans

2. Caching:
   - Implement Redis caching for frequently accessed data
   - Use HTTP caching headers appropriately

## Troubleshooting

### Common Issues

1. Database connection failures:
   - Check database credentials
   - Verify network connectivity
   - Check connection pool limits

2. Memory issues:
   - Monitor memory usage
   - Adjust Docker memory limits
   - Optimize application memory usage

3. Performance degradation:
   - Check for slow database queries
   - Monitor CPU and memory usage
   - Review application logs for errors

### Logs and Metrics

1. Centralized logging:
   - Use ELK stack (Elasticsearch, Logstash, Kibana)
   - Or use cloud provider logging services

2. Metrics collection:
   - Use Prometheus for metrics collection
   - Visualize with Grafana dashboards