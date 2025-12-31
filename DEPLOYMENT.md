# Production Deployment Guide - M6r Portfolio Enterprise

## 🚀 Quick Deploy Checklist

- [ ] Environment variables configured
- [ ] Database created and migrated
- [ ] Redis/Memcached installed
- [ ] SSL certificate installed
- [ ] Firewall configured
- [ ] Backup system enabled
- [ ] Monitoring enabled
- [ ] Health checks passing

---

## Table of Contents

1. [Server Setup](#server-setup)
2. [Dependencies](#dependencies)
3. [Configuration](#configuration)
4. [Database Setup](#database-setup)
5. [Application Setup](#application-setup)
6. [Web Server (Nginx)](#web-server-nginx)
7. [Process Manager (Systemd)](#process-manager-systemd)
8. [SSL Certificate](#ssl-certificate)
9. [Monitoring Setup](#monitoring-setup)
10. [Backup Configuration](#backup-configuration)
11. [Deployment Script](#deployment-script)
12. [Troubleshooting](#troubleshooting)

---

## Server Setup

### Minimum Requirements

- **OS**: Ubuntu 22.04 LTS / Debian 11 / CentOS 8
- **CPU**: 2 cores
- **RAM**: 4 GB
- **Storage**: 20 GB SSD
- **Network**: Static IP address

### Initial Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install essentials
sudo apt install -y build-essential python3-dev python3-pip python3-venv
sudo apt install -y git nginx supervisor redis-server memcached

# Create application user
sudo useradd -m -s /bin/bash portfolio
sudo usermod -aG sudo portfolio
```

---

## Dependencies

### System Packages

```bash
# Python 3.11
sudo apt install -y python3.11 python3.11-venv python3.11-dev

# Database (PostgreSQL recommended for production)
sudo apt install -y postgresql postgresql-contrib libpq-dev

# Redis
sudo apt install -y redis-server

# Optional: Memcached
sudo apt install -y memcached libmemcached-tools
```

### Python Dependencies

```bash
# Switch to portfolio user
sudo su - portfolio

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
pip install gunicorn gevent
```

---

## Configuration

### Environment Variables

Create `/home/portfolio/portfolio/.env`:

```bash
# Flask
FLASK_APP=enterprise.py
FLASK_ENV=production
SECRET_KEY=your-super-secret-key-change-this

# Database (PostgreSQL)
DATABASE_URL=postgresql://portfolio:password@localhost/portfolio_db

# Redis
CACHE_TYPE=redis
CACHE_REDIS_HOST=localhost
CACHE_REDIS_PORT=6379
CACHE_REDIS_DB=0
RATELIMIT_STORAGE_URL=redis://localhost:6379

# JWT
JWT_SECRET_KEY=your-jwt-secret-key-change-this
JWT_ACCESS_TOKEN_EXPIRES=3600
JWT_REFRESH_TOKEN_EXPIRES=604800

# Email (SMTP)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password

# Webhooks (Optional)
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/YOUR/WEBHOOK/URL
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/YOUR/WEBHOOK

# Monitoring
ENABLE_PERFORMANCE_MONITORING=True
HEALTH_CHECK_INTERVAL=300

# Features
ENABLE_BACKGROUND_TASKS=True
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Security
SESSION_COOKIE_SECURE=True
SESSION_COOKIE_HTTPONLY=True
SESSION_COOKIE_SAMESITE=Lax
```

### Generate Secrets

```bash
# Generate SECRET_KEY
python3 -c "import secrets; print(secrets.token_hex(32))"

# Generate JWT_SECRET_KEY
python3 -c "import secrets; print(secrets.token_hex(32))"
```

---

## Database Setup

### PostgreSQL

```bash
# Switch to postgres user
sudo -u postgres psql

# Create database and user
CREATE DATABASE portfolio_db;
CREATE USER portfolio WITH PASSWORD 'your-secure-password';
GRANT ALL PRIVILEGES ON DATABASE portfolio_db TO portfolio;
ALTER DATABASE portfolio_db OWNER TO portfolio;
\q

# Test connection
psql -U portfolio -d portfolio_db -h localhost
```

### Initialize Database

```bash
# Switch to portfolio user
sudo su - portfolio
cd /home/portfolio/portfolio
source venv/bin/activate

# Create tables
python cli.py db create

# Seed initial data
python cli.py db seed
```

---

## Application Setup

### Clone Repository

```bash
sudo su - portfolio
cd /home/portfolio

# Clone your repository
git clone https://github.com/yourusername/portfolio.git
cd portfolio

# Install dependencies
source venv/bin/activate
pip install -r requirements.txt
```

### Directory Structure

```bash
mkdir -p /home/portfolio/portfolio/{logs,backups,uploads}
chmod 755 /home/portfolio/portfolio/{logs,backups,uploads}
```

### Test Application

```bash
# Run development server
python cli.py server run --port 5000

# In another terminal, test
curl http://localhost:5000/health
```

---

## Web Server (Nginx)

### Nginx Configuration

Create `/etc/nginx/sites-available/portfolio`:

```nginx
upstream portfolio_app {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Security Headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Logging
    access_log /var/log/nginx/portfolio_access.log;
    error_log /var/log/nginx/portfolio_error.log;

    # Static files
    location /static {
        alias /home/portfolio/portfolio/static;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    # Media files
    location /uploads {
        alias /home/portfolio/portfolio/uploads;
        expires 7d;
    }

    # Application
    location / {
        proxy_pass http://portfolio_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # Health check
    location /health {
        proxy_pass http://portfolio_app;
        access_log off;
    }
}
```

### Enable Site

```bash
sudo ln -s /etc/nginx/sites-available/portfolio /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

---

## Process Manager (Systemd)

### Gunicorn Service

Create `/etc/systemd/system/portfolio.service`:

```ini
[Unit]
Description=M6r Portfolio Enterprise
After=network.target postgresql.service redis.service

[Service]
Type=notify
User=portfolio
Group=portfolio
WorkingDirectory=/home/portfolio/portfolio
Environment="PATH=/home/portfolio/portfolio/venv/bin"
ExecStart=/home/portfolio/portfolio/venv/bin/gunicorn \
    --bind 127.0.0.1:8000 \
    --workers 4 \
    --worker-class gevent \
    --worker-connections 1000 \
    --max-requests 1000 \
    --max-requests-jitter 50 \
    --timeout 60 \
    --keep-alive 5 \
    --log-level info \
    --access-logfile /home/portfolio/portfolio/logs/access.log \
    --error-logfile /home/portfolio/portfolio/logs/error.log \
    enterprise:app

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Background Tasks Service

Create `/etc/systemd/system/portfolio-tasks.service`:

```ini
[Unit]
Description=M6r Portfolio Background Tasks
After=network.target postgresql.service redis.service

[Service]
Type=simple
User=portfolio
Group=portfolio
WorkingDirectory=/home/portfolio/portfolio
Environment="PATH=/home/portfolio/portfolio/venv/bin"
ExecStart=/home/portfolio/portfolio/venv/bin/python automation.py

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Enable Services

```bash
sudo systemctl daemon-reload
sudo systemctl enable portfolio portfolio-tasks
sudo systemctl start portfolio portfolio-tasks

# Check status
sudo systemctl status portfolio
sudo systemctl status portfolio-tasks
```

---

## SSL Certificate

### Let's Encrypt (Certbot)

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Obtain certificate
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal (already configured by certbot)
sudo certbot renew --dry-run
```

---

## Monitoring Setup

### Application Monitoring

```bash
# Create monitoring script
cat > /home/portfolio/portfolio/monitor.py << 'EOF'
from monitoring import health_checker, system_monitor, performance_monitor
import json
import time

while True:
    health = health_checker.run_checks()
    system = system_monitor.get_all_metrics()
    perf = performance_monitor.get_metrics()
    
    # Log metrics
    with open('logs/metrics.json', 'a') as f:
        json.dump({
            'timestamp': time.time(),
            'health': health,
            'system': system,
            'performance': perf
        }, f)
        f.write('\n')
    
    time.sleep(60)
EOF
```

### System Monitoring (Optional)

```bash
# Install monitoring tools
sudo apt install -y htop iotop nethogs

# For advanced monitoring, consider:
# - Prometheus + Grafana
# - ELK Stack (Elasticsearch, Logstash, Kibana)
# - DataDog, New Relic, etc.
```

---

## Backup Configuration

### Automated Backups

Create `/home/portfolio/backup.sh`:

```bash
#!/bin/bash

BACKUP_DIR="/home/portfolio/backups"
DATE=$(date +%Y%m%d_%H%M%S)

# Database backup
pg_dump -U portfolio portfolio_db | gzip > "$BACKUP_DIR/db_$DATE.sql.gz"

# Files backup
tar -czf "$BACKUP_DIR/files_$DATE.tar.gz" \
    /home/portfolio/portfolio/uploads \
    /home/portfolio/portfolio/logs

# Clean old backups (keep 30 days)
find "$BACKUP_DIR" -name "*.gz" -mtime +30 -delete

# Upload to cloud storage (optional)
# aws s3 sync "$BACKUP_DIR" s3://your-bucket/backups/
```

### Cron Job

```bash
# Edit crontab
crontab -e

# Add backup job (daily at 2 AM)
0 2 * * * /home/portfolio/backup.sh
```

---

## Deployment Script

Create `deploy.sh`:

```bash
#!/bin/bash

set -e

echo "🚀 Deploying M6r Portfolio Enterprise..."

# Pull latest code
echo "📥 Pulling latest code..."
git pull origin main

# Activate virtual environment
source venv/bin/activate

# Install/update dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Run database migrations
echo "🗄️  Running migrations..."
python cli.py db create

# Run tests
echo "🧪 Running tests..."
python cli.py test

# Collect static files
echo "📁 Collecting static files..."
# python cli.py collect-static (if implemented)

# Restart services
echo "♻️  Restarting services..."
sudo systemctl restart portfolio portfolio-tasks

# Clear cache
echo "🧹 Clearing cache..."
python cli.py cache clear

# Health check
echo "🏥 Running health check..."
sleep 5
curl -f http://localhost:8000/health || exit 1

echo "✅ Deployment completed successfully!"
```

Make executable:

```bash
chmod +x deploy.sh
```

---

## Troubleshooting

### Check Logs

```bash
# Application logs
tail -f /home/portfolio/portfolio/logs/error.log
tail -f /home/portfolio/portfolio/logs/access.log

# System logs
sudo journalctl -u portfolio -f
sudo journalctl -u portfolio-tasks -f

# Nginx logs
sudo tail -f /var/log/nginx/portfolio_error.log
```

### Common Issues

**Service won't start**:
```bash
# Check status
sudo systemctl status portfolio

# Check syntax
source venv/bin/activate
python -m py_compile enterprise.py
```

**Database connection error**:
```bash
# Test connection
psql -U portfolio -d portfolio_db -h localhost

# Check PostgreSQL status
sudo systemctl status postgresql
```

**Redis connection error**:
```bash
# Test Redis
redis-cli ping

# Check Redis status
sudo systemctl status redis
```

**Permission errors**:
```bash
# Fix ownership
sudo chown -R portfolio:portfolio /home/portfolio/portfolio

# Fix permissions
chmod 755 /home/portfolio/portfolio
chmod 644 /home/portfolio/portfolio/.env
```

### Performance Issues

```bash
# Check system resources
htop

# Check database performance
sudo -u postgres psql portfolio_db -c "SELECT * FROM pg_stat_activity;"

# Check Redis memory
redis-cli info memory

# Restart services
sudo systemctl restart portfolio redis nginx
```

---

## Security Checklist

- [ ] Firewall configured (ufw/iptables)
- [ ] SSH key-based authentication only
- [ ] Fail2ban installed and configured
- [ ] Database backups encrypted
- [ ] Environment variables secured
- [ ] HTTPS enforced
- [ ] Security headers enabled
- [ ] Rate limiting active
- [ ] Intrusion detection (optional)

### Firewall Setup

```bash
# Enable firewall
sudo ufw enable

# Allow SSH, HTTP, HTTPS
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp

# Check status
sudo ufw status
```

---

## Maintenance

### Regular Tasks

**Daily**:
- Check application logs
- Review health checks
- Monitor disk space

**Weekly**:
- Review performance metrics
- Check database size
- Test backups

**Monthly**:
- Update dependencies
- Security audit
- Performance optimization

### Update Dependencies

```bash
cd /home/portfolio/portfolio
source venv/bin/activate

# Check for updates
pip list --outdated

# Update packages
pip install --upgrade package-name

# Update requirements
pip freeze > requirements.txt

# Test and deploy
./deploy.sh
```

---

## Scaling

### Horizontal Scaling

**Load Balancer** (Nginx):

```nginx
upstream portfolio_cluster {
    least_conn;
    server 10.0.1.10:8000;
    server 10.0.1.11:8000;
    server 10.0.1.12:8000;
}
```

### Vertical Scaling

**Increase Gunicorn workers**:

```bash
# Edit service file
# workers = (2 * CPU_CORES) + 1
--workers 9
```

---

## Support

For deployment issues:
- Check logs first
- Run `python cli.py doctor`
- Visit project documentation
- Contact support

---

**Last Updated**: 2024
**Version**: 2.0 Enterprise
