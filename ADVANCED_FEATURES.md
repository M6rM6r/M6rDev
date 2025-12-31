# M6r Portfolio - Enterprise Features Documentation

## 🚀 New Advanced Features

This document covers the advanced enterprise-grade features added to M6r Portfolio.

## Table of Contents

1. [Caching System](#caching-system)
2. [Rate Limiting](#rate-limiting)
3. [CORS Configuration](#cors-configuration)
4. [Authentication System](#authentication-system)
5. [Advanced Search](#advanced-search)
6. [Data Export](#data-export)
7. [CLI Tools](#cli-tools)
8. [Webhooks](#webhooks)
9. [Performance Monitoring](#performance-monitoring)
10. [API Versioning](#api-versioning)
11. [Automation](#automation)

---

## Caching System

**File**: `cache.py`

Multi-backend caching support with Redis, Memcached, Filesystem, and Simple in-memory caching.

### Setup

```python
from cache import cache_manager

# Initialize with backend
cache_manager.init('redis', host='localhost', port=6379)
# Or: 'memcached', 'filesystem', 'simple'
```

### Usage

```python
# Cache decorator
@cache_manager.cached(timeout=300)
def expensive_operation():
    return {'data': 'value'}

# Manual caching
cache_manager.set('key', 'value', timeout=600)
value = cache_manager.get('key')

# Clear cache
cache_manager.clear()

# Stats
stats = cache_manager.get_stats()
```

### Predefined Configs

```python
cache_manager.init_production()  # Redis with 1 hour default
cache_manager.init_development()  # Simple cache
```

---

## Rate Limiting

**File**: `middleware.py`

Protect endpoints from abuse with configurable rate limits.

### Setup

```python
from middleware import init_rate_limiter

init_rate_limiter(app)
```

### Usage

```python
from middleware import rate_limit_api, rate_limit_auth, rate_limit_contact

@app.route('/api/data')
@rate_limit_api  # 100/hour per IP
def get_data():
    return jsonify({'data': 'value'})

@app.route('/login')
@rate_limit_auth  # 10/hour per IP
def login():
    return jsonify({'token': 'xyz'})

@app.route('/contact', methods=['POST'])
@rate_limit_contact  # 5/hour per IP
def contact():
    return jsonify({'message': 'sent'})
```

### Custom Limits

```python
from flask_limiter import Limiter

@app.route('/custom')
@limiter.limit("50 per day")
def custom_endpoint():
    return "OK"
```

---

## CORS Configuration

**File**: `middleware.py`

Enable cross-origin requests with flexible configuration.

### Setup

```python
from middleware import init_cors

init_cors(app, origins=['https://example.com'])
```

### Options

```python
init_cors(
    app,
    origins=['*'],  # Allowed origins
    methods=['GET', 'POST', 'PUT', 'DELETE'],
    allow_headers=['Content-Type', 'Authorization']
)
```

---

## Authentication System

**File**: `auth.py`

Complete JWT-based authentication with refresh tokens, API keys, 2FA, and RBAC.

### JWT Authentication

```python
from auth import jwt_manager

# Generate token
token = jwt_manager.generate_token(user_id=123, role='admin')

# Verify token
payload = jwt_manager.verify_token(token)

# Refresh token
refresh = jwt_manager.generate_refresh_token(user_id=123)
new_token = jwt_manager.refresh_access_token(refresh)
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

```python
from auth import api_key_manager

# Generate API key
key, secret = api_key_manager.generate_key(
    name='Production API',
    user_id=123
)

# Validate
is_valid = api_key_manager.validate_key(key)

# Revoke
api_key_manager.revoke_key(key)
```

### Two-Factor Authentication

```python
from auth import two_factor_manager

# Generate code
code = two_factor_manager.generate_code(user_id=123)
# Sends code via email/SMS

# Verify
is_valid = two_factor_manager.verify_code(user_id=123, code='123456')
```

---

## Advanced Search

**File**: `search.py`

Powerful search engine with filtering, pagination, faceted search, and autocomplete.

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

### Advanced Features

```python
# Faceted search
results = search_engine.faceted_search(
    query='python',
    facets=['category', 'status']
)

# Autocomplete
suggestions = search_engine.autocomplete(
    query='pyt',
    index='projects',
    limit=5
)

# Complex queries
results = search_engine.search(
    query='title:"Machine Learning" category:AI -archived',
    index='projects'
)
```

### Query Syntax

- **Phrases**: `"machine learning"`
- **Field queries**: `title:Python`, `category:Web`
- **Exclusions**: `-archived`, `-status:draft`
- **OR operator**: `Python OR JavaScript`
- **AND operator**: `Python AND Flask` (default)

---

## Data Export

**File**: `export.py`

Export data in multiple formats: CSV, JSON, Excel, XML, HTML, Markdown.

### Usage

```python
from export import export_manager

# CSV export
csv_data = export_manager.export_csv(
    data=[{'name': 'John', 'email': 'john@example.com'}],
    filename='contacts.csv'
)

# Excel export with styling
excel_file = export_manager.export_excel(
    data=[{'name': 'John', 'age': 30}],
    sheet_name='Users',
    filename='users.xlsx',
    bold_headers=True
)

# JSON export
json_data = export_manager.export_json(
    data={'users': [...]},
    filename='data.json',
    pretty=True
)

# HTML table
html = export_manager.export_html(
    data=[...],
    title='Report',
    theme='modern'
)
```

### Reports

```python
# Summary report
report = export_manager.generate_summary_report(
    title='Monthly Report',
    data={
        'total_users': 100,
        'active_users': 85,
        'revenue': 5000
    }
)

# Analytics report
report = export_manager.generate_analytics_report(
    metrics={
        'page_views': 10000,
        'unique_visitors': 3000
    },
    period='Last 30 days'
)
```

---

## CLI Tools

**File**: `cli.py`

Comprehensive command-line interface for management tasks.

### Database Commands

```bash
# Create database
python cli.py db create

# Seed with sample data
python cli.py db seed

# Reset database
python cli.py db reset

# Backup
python cli.py db backup
```

### Data Commands

```bash
# Export data
python cli.py data export --format json --output data.json
python cli.py data export --format csv --output contacts.csv

# Show statistics
python cli.py data stats
```

### User Commands

```bash
# Create user
python cli.py user create --email admin@example.com --role admin

# List users
python cli.py user list

# Delete user
python cli.py user delete --email user@example.com
```

### API Key Commands

```bash
# Generate API key
python cli.py api generate-key --name "Production API"

# List keys
python cli.py api list-keys

# Revoke key
python cli.py api revoke-key --key abc123
```

### Cache Commands

```bash
# Clear cache
python cli.py cache clear

# Show cache stats
python cli.py cache stats
```

### Server Commands

```bash
# Run development server
python cli.py server run --port 5000 --debug

# Run production server (gunicorn)
python cli.py server production --workers 4 --port 8000
```

### Utility Commands

```bash
# Run tests
python cli.py test

# Run linter
python cli.py lint

# Show version
python cli.py version

# Health check
python cli.py doctor
```

---

## Webhooks

**File**: `webhooks.py`

Send notifications to external services on events.

### Setup

```python
from webhooks import webhook_manager

# Register webhook
webhook_manager.register(
    name='slack_notifications',
    url='https://hooks.slack.com/services/xxx',
    events=['contact_created', 'newsletter_subscribed'],
    secret='your_secret_key'
)
```

### Trigger Webhooks

```python
# Manual trigger
webhook_manager.send('contact_created', {
    'name': 'John Doe',
    'email': 'john@example.com'
})

# Decorator trigger
from webhooks import webhook_trigger

@webhook_trigger('contact_created')
def create_contact(data):
    # Create contact
    return contact.to_dict()
```

### Built-in Integrations

```python
# Slack
from webhooks import SlackWebhook

slack = SlackWebhook('https://hooks.slack.com/services/xxx')
slack.send('New contact received!', channel='#notifications')

# Discord
from webhooks import DiscordWebhook

discord = DiscordWebhook('https://discord.com/api/webhooks/xxx')
discord.send('New subscriber!', username='Portfolio Bot')
```

### Webhook Events

- `contact_created` - New contact form submission
- `newsletter_subscribed` - New newsletter subscription
- `project_viewed` - Project page viewed
- `api_error` - API error occurred
- `admin_action` - Admin performed action
- `data_export` - Data export completed
- `user_login` - User logged in
- `user_logout` - User logged out

---

## Performance Monitoring

**File**: `monitoring.py`

Track application performance, system resources, and health.

### Performance Metrics

```python
from monitoring import performance_monitor

# Get metrics
metrics = performance_monitor.get_metrics()
# Returns: avg_response_time, p95, p99, error_count, etc.

# Endpoint-specific metrics
endpoint_metrics = performance_monitor.get_endpoint_metrics('/api/contacts')

# Slow queries
slow = performance_monitor.get_slow_queries(limit=10)
```

### System Monitoring

```python
from monitoring import system_monitor

# CPU usage
cpu = system_monitor.get_cpu_usage()

# Memory usage
memory = system_monitor.get_memory_usage()

# Disk usage
disk = system_monitor.get_disk_usage()

# Process info
process = system_monitor.get_process_info()

# All metrics
all_metrics = system_monitor.get_all_metrics()
```

### Health Checks

```python
from monitoring import health_checker

# Run all health checks
health = health_checker.run_checks()
# Returns: {healthy: bool, checks: {...}}

# Register custom check
def check_api():
    # Check external API
    return True, "API is reachable"

health_checker.register_check('external_api', check_api)
```

### Metrics Collection

```python
from monitoring import metrics_collector

# Record metric
metrics_collector.record('api_calls', 1, tags={'endpoint': '/api/data'})

# Get aggregated metric
avg = metrics_collector.get_metric('api_calls', aggregation='avg')
```

### Automatic Tracking

```python
from monitoring import performance_middleware

# Add to Flask app
performance_middleware(app)

# Or use decorator
from monitoring import monitor_performance

@app.route('/api/data')
@monitor_performance
def get_data():
    return jsonify({'data': 'value'})
```

---

## API Versioning

**File**: `api_versions.py`

Support multiple API versions simultaneously with backward compatibility.

### Setup

```python
from api_versions import api_v1, api_v2

app.register_blueprint(api_v1)
app.register_blueprint(api_v2)
```

### URL-based Versioning

```
GET /api/v1/contacts  → API v1 response
GET /api/v2/contacts  → API v2 response (paginated)
```

### Header-based Versioning

```http
GET /api/contacts
X-API-Version: v2

# Or
Accept: application/vnd.m6r.v2+json
```

### API v1 Features

- Basic CRUD operations
- Simple response format
- No pagination

### API v2 Features

- Pagination on list endpoints
- Advanced filtering
- Enhanced validation
- Webhook integration
- Richer response format

### Version Decorator

```python
from api_versions import APIVersion

api = APIVersion(app)

@app.route('/api/users')
@api.version('2')
def get_users_v2():
    return jsonify({'version': 2, 'users': [...]})
```

### Deprecation

```python
api.register_version('1', deprecated=True, 
    deprecation_message='API v1 will be removed on 2024-12-31')
```

---

## Automation

**File**: `automation.py`

Scheduled jobs, background tasks, and deployment automation.

### Scheduled Jobs

```python
from automation import setup_scheduled_jobs, run_scheduler

# Setup jobs
setup_scheduled_jobs()

# Run scheduler (blocking)
run_scheduler()
```

### Default Schedule

- **Daily 2 AM**: Cleanup old analytics
- **Every 6 hours**: Database backup
- **Daily 9 AM**: Send digest email
- **Every hour**: Update cache
- **Every 15 minutes**: Health check
- **Sunday 3 AM**: Database optimization

### Background Tasks

```python
from automation import task_runner

# Add task
task_runner.add_task(
    func=my_function,
    interval_seconds=300,  # 5 minutes
    name='my_task'
)

# Start runner
task_runner.start()
```

### Maintenance Mode

```python
from automation import maintenance_mode, maintenance_required

# Enable maintenance
maintenance_mode.enable("Scheduled maintenance in progress")

# Disable
maintenance_mode.disable()

# Protect route
@app.route('/api/data')
@maintenance_required
def get_data():
    return jsonify({'data': 'value'})
```

### Auto Backup

```python
from automation import AutoBackup

backup = AutoBackup(backup_dir='backups')

# Backup database
backup.backup_database()

# Backup files
backup.backup_files(['config.py', 'app.py'])

# Cleanup old backups
backup.cleanup_old_backups(days=30)
```

### Deployment

```python
from automation import DeploymentHelper

# Run migrations
DeploymentHelper.run_migrations()

# Seed database
DeploymentHelper.seed_database()

# Full deployment
success = DeploymentHelper.full_deployment()
```

---

## Installation

### Additional Dependencies

```bash
pip install redis memcached psutil schedule openpyxl click
```

### Redis Setup (Optional)

```bash
# Ubuntu/Debian
sudo apt-get install redis-server
sudo systemctl start redis

# macOS
brew install redis
brew services start redis

# Windows
# Download from https://github.com/microsoftarchive/redis/releases
```

### Memcached Setup (Optional)

```bash
# Ubuntu/Debian
sudo apt-get install memcached
sudo systemctl start memcached

# macOS
brew install memcached
brew services start memcached
```

---

## Configuration

### Environment Variables

```bash
# Caching
CACHE_TYPE=redis  # redis, memcached, filesystem, simple
CACHE_REDIS_HOST=localhost
CACHE_REDIS_PORT=6379
CACHE_REDIS_DB=0

# Rate Limiting
RATELIMIT_STORAGE_URL=redis://localhost:6379

# JWT Authentication
JWT_SECRET_KEY=your-secret-key
JWT_ACCESS_TOKEN_EXPIRES=3600
JWT_REFRESH_TOKEN_EXPIRES=604800

# Webhooks
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/xxx
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/xxx

# Monitoring
ENABLE_PERFORMANCE_MONITORING=True
HEALTH_CHECK_INTERVAL=300
```

---

## Usage Examples

### Complete Authentication Flow

```python
from auth import jwt_manager, password_manager, two_factor_manager

# 1. Register user
password_hash = password_manager.hash_password('secure_password')

# 2. Login
if password_manager.verify_password('secure_password', password_hash):
    # Send 2FA code
    two_factor_manager.generate_code(user_id=123)
    
# 3. Verify 2FA
if two_factor_manager.verify_code(123, '123456'):
    # Generate tokens
    access_token = jwt_manager.generate_token(123, role='user')
    refresh_token = jwt_manager.generate_refresh_token(123)
    
# 4. Use token
@app.route('/protected')
@token_required
def protected(current_user):
    return jsonify({'user': current_user})
```

### Search with Export

```python
from search import search_engine
from export import export_manager

# Search
results = search_engine.search(
    query='python flask',
    index='projects',
    filters={'status': 'active'}
)

# Export to Excel
export_manager.export_excel(
    data=results['results'],
    filename='search_results.xlsx',
    sheet_name='Projects'
)
```

### Monitoring Dashboard

```python
from monitoring import performance_monitor, system_monitor, health_checker

@app.route('/admin/metrics')
def metrics_dashboard():
    return jsonify({
        'performance': performance_monitor.get_metrics(),
        'system': system_monitor.get_all_metrics(),
        'health': health_checker.run_checks()
    })
```

---

## Best Practices

1. **Caching**: Use Redis for production, Simple for development
2. **Rate Limiting**: Adjust limits based on your traffic patterns
3. **Authentication**: Always use HTTPS in production
4. **Webhooks**: Use secrets for signature verification
5. **Monitoring**: Set up alerts for health check failures
6. **Backups**: Automate daily backups
7. **API Versioning**: Deprecate old versions gradually
8. **Search**: Index data regularly for best results

---

## Troubleshooting

### Redis Connection Error

```bash
# Check if Redis is running
redis-cli ping
# Should return: PONG

# Check connection
redis-cli -h localhost -p 6379
```

### Rate Limit Issues

```python
# Clear rate limit for IP
from flask_limiter import Limiter
limiter.reset()
```

### Cache Problems

```python
# Clear all cache
from cache import cache_manager
cache_manager.clear()

# Check cache stats
stats = cache_manager.get_stats()
print(stats)
```

### Performance Issues

```python
# Check slow queries
from monitoring import performance_monitor
slow = performance_monitor.get_slow_queries(limit=20)

# Reset metrics
performance_monitor.reset()
```

---

## Support

For issues or questions:
- Check logs: `tail -f logs/app.log`
- Run health check: `python cli.py doctor`
- View metrics: Visit `/admin/metrics`

---

**Created**: 2024
**Version**: 2.0
**License**: MIT
