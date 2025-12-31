# ⚡ M6r Portfolio - Quick Reference Card

## 🚀 Quick Start

```bash
# Install & Setup
pip install -r requirements.txt
python cli.py db create
python cli.py db seed

# Run Development
python enterprise.py

# Run Production
python cli.py server production --workers 4 --port 8000
```

---

## 📋 Most Used Commands

### Database
```bash
python cli.py db create          # Create database
python cli.py db seed            # Add sample data
python cli.py db reset           # Reset database
python cli.py db backup          # Backup database
```

### Server
```bash
python cli.py server run         # Dev server (port 5000)
python cli.py server production  # Production (Gunicorn)
```

### Data
```bash
python cli.py data export --format json    # Export JSON
python cli.py data export --format csv     # Export CSV
python cli.py data stats                   # Show stats
```

### Cache
```bash
python cli.py cache clear        # Clear all cache
python cli.py cache stats        # Cache statistics
```

### Health
```bash
python cli.py doctor             # System health check
curl http://localhost:5000/health
```

---

## 🔑 Authentication

### Generate JWT Token
```python
from auth import jwt_manager

token = jwt_manager.generate_token(user_id=123, role='admin')
```

### Protected Routes
```python
from auth import token_required, admin_required

@app.route('/protected')
@token_required
def protected_route(current_user):
    return jsonify({'user': current_user})

@app.route('/admin')
@admin_required
def admin_route(current_user):
    return jsonify({'admin': True})
```

### API Keys
```bash
# Generate key
python cli.py api generate-key --name "Production"

# List keys
python cli.py api list-keys

# Revoke key
python cli.py api revoke-key --key abc123
```

---

## 💾 Caching

### Initialize
```python
from cache import cache_manager

# Redis (production)
cache_manager.init('redis', host='localhost', port=6379)

# Simple (development)
cache_manager.init('simple')
```

### Use Cache
```python
# Decorator
@cache_manager.cached(timeout=300)
def expensive_function():
    return {'data': 'value'}

# Manual
cache_manager.set('key', 'value', timeout=600)
value = cache_manager.get('key')
```

---

## 🔍 Search

### Basic Search
```python
from search import search_engine

results = search_engine.search(
    query='python flask',
    index='projects',
    page=1,
    per_page=20
)
```

### Advanced Query
```
title:"Machine Learning" category:AI -archived status:active
```

---

## 📊 Export Data

### Export to CSV
```python
from export import export_manager

csv_data = export_manager.export_csv(
    data=[{'name': 'John', 'email': 'john@example.com'}],
    filename='contacts.csv'
)
```

### Export to Excel
```python
excel_file = export_manager.export_excel(
    data=[{'name': 'John', 'age': 30}],
    filename='users.xlsx',
    bold_headers=True
)
```

---

## 🪝 Webhooks

### Register Webhook
```python
from webhooks import webhook_manager

webhook_manager.register(
    name='slack',
    url='https://hooks.slack.com/services/xxx',
    events=['contact_created', 'newsletter_subscribed'],
    secret='your_secret'
)
```

### Trigger Webhook
```python
webhook_manager.send('contact_created', {
    'name': 'John Doe',
    'email': 'john@example.com'
})
```

### Decorator
```python
from webhooks import webhook_trigger

@webhook_trigger('contact_created')
def create_contact(data):
    # Create contact
    return contact.to_dict()
```

---

## 📈 Monitoring

### Get Metrics
```python
from monitoring import performance_monitor, system_monitor

# Performance
metrics = performance_monitor.get_metrics()

# System
system = system_monitor.get_all_metrics()

# Slow queries
slow = performance_monitor.get_slow_queries(limit=10)
```

### Health Check
```python
from monitoring import health_checker

health = health_checker.run_checks()
print(health['healthy'])  # True/False
```

---

## 🔒 Rate Limiting

### Apply Limits
```python
from middleware import rate_limit_api, rate_limit_auth, rate_limit_contact

@app.route('/api/data')
@rate_limit_api  # 100/hour
def get_data():
    return jsonify({'data': 'value'})

@app.route('/login')
@rate_limit_auth  # 10/hour
def login():
    return jsonify({'token': 'xyz'})
```

### Custom Limit
```python
from flask_limiter import Limiter

@app.route('/custom')
@limiter.limit("50 per day")
def custom_endpoint():
    return "OK"
```

---

## 🌐 API Versions

### URLs
```
/api/v1/contacts  → API v1
/api/v2/contacts  → API v2 (paginated, filtered)
```

### Headers
```http
GET /api/contacts
X-API-Version: v2
```

---

## ⏰ Scheduled Tasks

### Default Schedule
- **Daily 2 AM**: Cleanup old analytics
- **Every 6 hours**: Database backup
- **Daily 9 AM**: Digest email
- **Every hour**: Update cache
- **Every 15 min**: Health check
- **Sunday 3 AM**: Database optimization

### Add Custom Task
```python
from automation import task_runner

task_runner.add_task(
    func=my_function,
    interval_seconds=300,
    name='my_task'
)
```

---

## 🛡️ Security Headers

**Automatically Added**:
- Strict-Transport-Security
- X-Frame-Options
- X-Content-Type-Options
- X-XSS-Protection
- Content-Security-Policy

---

## 📦 Environment Variables

```bash
# Required
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://user:pass@localhost/db

# Optional
CACHE_TYPE=redis
CACHE_REDIS_HOST=localhost
CACHE_REDIS_PORT=6379
JWT_SECRET_KEY=your-jwt-secret
JWT_ACCESS_TOKEN_EXPIRES=3600
ENABLE_PERFORMANCE_MONITORING=True
```

---

## 🔧 Testing

```bash
# Run all tests
python cli.py test

# Run specific test file
pytest test_app.py -v

# With coverage
pytest --cov=. --cov-report=html

# Lint code
python cli.py lint
```

---

## 📊 Admin Endpoints

```
GET  /admin/metrics          # Performance & system metrics
GET  /admin/webhooks         # Webhook stats & history
GET  /admin/cache            # Cache statistics
POST /admin/cache/clear      # Clear cache
POST /admin/search/reindex   # Reindex search
```

---

## 🚨 Troubleshooting

### Check Logs
```bash
tail -f logs/error.log
tail -f logs/access.log
```

### Clear Cache
```bash
python cli.py cache clear
```

### Reset Database
```bash
python cli.py db reset
```

### Health Check
```bash
python cli.py doctor
curl http://localhost:5000/health
```

### Redis Connection
```bash
redis-cli ping  # Should return PONG
```

---

## 📞 Common HTTP Codes

- **200** OK
- **201** Created
- **400** Bad Request (validation error)
- **401** Unauthorized (missing/invalid token)
- **403** Forbidden (insufficient permissions)
- **404** Not Found
- **429** Rate Limit Exceeded
- **500** Internal Server Error
- **503** Service Unavailable (maintenance)

---

## 🎯 Best Practices

1. **Always use HTTPS in production**
2. **Set strong SECRET_KEY and JWT_SECRET_KEY**
3. **Use Redis for caching in production**
4. **Enable performance monitoring**
5. **Set up automated backups**
6. **Monitor health checks**
7. **Use API versioning for public APIs**
8. **Rate limit all public endpoints**
9. **Validate and sanitize all inputs**
10. **Keep dependencies updated**

---

## 📚 Documentation

- `ADVANCED_FEATURES.md` - Feature documentation
- `DEPLOYMENT.md` - Production deployment guide
- `WAVE2_SUMMARY.md` - Feature summary
- `IMPROVEMENTS.md` - Wave 1 improvements
- `QUICKSTART.md` - Quick start guide

---

## 🔗 Quick Links

**Development**:
- App: http://localhost:5000
- Health: http://localhost:5000/health
- Metrics: http://localhost:5000/admin/metrics

**API v1**: http://localhost:5000/api/v1/
**API v2**: http://localhost:5000/api/v2/

---

## 💡 Tips

### Speed Up Development
```python
# Use simple cache in dev
CACHE_TYPE=simple

# Disable background tasks in dev
ENABLE_BACKGROUND_TASKS=False
```

### Performance Boost
```python
# Use Redis in production
CACHE_TYPE=redis

# Enable monitoring
ENABLE_PERFORMANCE_MONITORING=True

# Optimize workers
gunicorn --workers 9  # (2 * CPU_CORES) + 1
```

### Debug Issues
```python
# Enable debug mode
FLASK_ENV=development
FLASK_DEBUG=True

# Check errors
python cli.py doctor
```

---

## 📧 Support

**Issues**: Check logs first → Run health check → Review docs

**Logs**: `logs/error.log`, `logs/access.log`

**Health**: `python cli.py doctor`

---

**Version**: 2.0 Enterprise  
**Updated**: 2024  
**License**: MIT

---

## 🎯 One-Liners

```bash
# Setup everything
pip install -r requirements.txt && python cli.py db create && python cli.py db seed

# Quick start
python enterprise.py

# Production deploy
./deploy.sh

# Health check
curl http://localhost:5000/health && python cli.py doctor

# Clear everything
python cli.py cache clear && python cli.py db reset

# Export all data
python cli.py data export --format json --output backup.json
```

---

**Keep this card handy!** 📌
