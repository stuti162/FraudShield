# Deployment Guide

## Deployment Options

### 1. Docker Compose (Development/Staging)

```bash
# Build and start all services
docker-compose up --build

# Run in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### 2. Kubernetes (Production)

```bash
# Apply configurations
kubectl apply -f k8s/

# Check deployment status
kubectl get pods -n fraudshield

# Scale detection service
kubectl scale deployment detection-service --replicas=5
```

### 3. Cloud Platforms

#### AWS
- ECS/EKS for container orchestration
- RDS for PostgreSQL
- ElastiCache for Redis
- S3 for model storage
- CloudWatch for monitoring

#### GCP
- GKE for Kubernetes
- Cloud SQL for PostgreSQL
- Memorystore for Redis
- Cloud Storage for models
- Cloud Monitoring

## Environment Variables

```bash
# Application
DEBUG=false
SECRET_KEY=your-production-secret-key
API_VERSION=v1

# Database
DATABASE_URL=postgresql://user:pass@host:5432/fraudshield
REDIS_URL=redis://host:6379

# ML Models
MODEL_PATH=/models
DEFAULT_MODEL=isolation_forest

# Security
JWT_SECRET=your-jwt-secret
JWT_EXPIRY_HOURS=24
CORS_ORIGINS=https://yourdomain.com

# Monitoring
SENTRY_DSN=your-sentry-dsn
LOG_LEVEL=INFO
```

## Health Checks

```bash
# Backend health
curl http://localhost:5000/health

# API status
curl http://localhost:5000/api/v1/status
```

## SSL/TLS Configuration

Use reverse proxy (Nginx/Traefik) with Let's Encrypt certificates.

## Monitoring

- Prometheus for metrics
- Grafana for dashboards
- PagerDuty for alerting
