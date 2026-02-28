# M6r.site IT Solutions - Security & Performance Guide

## Security Hardening Implementation

This guide outlines security best practices and performance optimization for the M6r.site platform.

---

## 1. Security Implementation Checklist

### Input Validation & Sanitization

```python
# app.py - Enhanced validation
def validate_contact_input(data):
    """Comprehensive input validation"""
    import re
    
    # Check required fields
    required = ['name', 'email', 'message']
    for field in required:
        if not data.get(field) or not str(data.get(field)).strip():
            return False, f"Missing: {field}"
    
    # Name validation
    name = str(data.get('name', '')).strip()
    if len(name) < 2 or len(name) > 100:
        return False, "Name must be 2-100 characters"
    
    # Email validation (RFC 5322 simplified)
    email = str(data.get('email', '')).strip()
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        return False, "Invalid email format"
    
    # Message validation
    message = str(data.get('message', '')).strip()
    if len(message) < 10 or len(message) > 5000:
        return False, "Message must be 10-5000 characters"
    
    # Prevent common injections
    dangerous_patterns = ['<script', 'javascript:', 'onerror=', 'onclick=']
    for pattern in dangerous_patterns:
        if pattern.lower() in message.lower():
            return False, "Invalid characters in message"
    
    return True, "Valid"
```

### CSRF Protection

```python
# Add to app.py
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect(app)

# In templates: {% csrf_token() %}
```

### Secure Headers

```python
# Add to app.py
@app.after_request
def set_security_headers(response):
    """Set security headers"""
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    return response
```

### Rate Limiting

```python
# Add to requirements.txt: Flask-Limiter

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

# Apply to sensitive endpoints
@app.route('/api/contact', methods=['POST'])
@limiter.limit("5 per hour")
def contact_api():
    # ... form handling
    pass
```

---

## 2. SQL Injection Prevention

```python
# Use parameterized queries (SQLAlchemy handles this)
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy(app)

# Safe - uses parameters
user = User.query.filter_by(email=email).first()

# NEVER do this (vulnerable):
# user = db.session.execute(f"SELECT * FROM users WHERE email = '{email}'")
```

---

## 3. XSS (Cross-Site Scripting) Prevention

```html
<!-- Use Jinja2 automatic escaping (enabled by default) -->
<!-- This is safe - HTML is escaped -->
<p>{{ user_input }}</p>

<!-- If you need to render HTML safely, use markupsafe -->
{% from markupsafe import escape %}
<p>{{ escape(user_input) }}</p>
```

---

## 4. Authentication Best Practices (Future Implementation)

```python
# Password hashing
from werkzeug.security import generate_password_hash, check_password_hash

# Hash password
hashed = generate_password_hash('password123', method='pbkdf2:sha256')

# Verify password
if check_password_hash(hashed, 'password123'):
    # Password is correct
    pass

# Session configuration
app.config['SESSION_COOKIE_SECURE'] = True  # HTTPS only
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=1)
```

---

## 5. Database Security

```python
# Use environment variables for credentials
import os
from dotenv import load_dotenv

load_dotenv()

# Never hardcode credentials
DATABASE_URL = os.getenv('DATABASE_URL')

# Enable SQL alchemy SQL logging for debugging only
# app.config['SQLALCHEMY_ECHO'] = True  # DISABLE in production
```

### .env File (DO NOT COMMIT)
```
DATABASE_URL=postgresql://user:password@localhost/m6rdb
SECRET_KEY=your-secret-key-here
FLASK_ENV=production
```

---

## 6. Performance Optimization

### Caching Strategy

```python
# Add to requirements.txt: Flask-Caching

from flask_caching import Cache

cache = Cache(app, config={
    'CACHE_TYPE': 'redis',
    'CACHE_REDIS_URL': 'redis://localhost:6379/0',
    'CACHE_DEFAULT_TIMEOUT': 300  # 5 minutes
})

# Cache API endpoints
@app.route('/api/services')
@cache.cached(timeout=3600)  # Cache for 1 hour
def get_services():
    return jsonify(PORTFOLIO['services'])

# Invalidate cache when data changes
@app.route('/api/contact', methods=['POST'])
def contact_api():
    # ... handle form
    cache.clear()  # Clear relevant cache
    return jsonify(...)
```

### Database Query Optimization

```python
# Use pagination for large datasets
from flask_sqlalchemy import Pagination

@app.route('/api/projects')
def get_projects():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Lazy load only needed data
    projects = Project.query.paginate(page=page, per_page=per_page)
    return jsonify({
        'data': [p.to_dict() for p in projects.items],
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': projects.total
        }
    })
```

### Asset Compression

```python
# Add to requirements.txt: Flask-Compress

from flask_compress import Compress

Compress(app)
```

### CDN Configuration

```html
<!-- Use CDN for external libraries -->
<!-- Instead of serving locally -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/library/version/library.min.js"></script>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/library/version/library.min.css">
```

---

## 7. Logging & Monitoring

```python
# Enhanced logging configuration
import logging
from logging.handlers import RotatingFileHandler

# Set up rotating file handler
file_handler = RotatingFileHandler(
    'logs/app.log',
    maxBytes=10485760,  # 10MB
    backupCount=10
)

formatter = logging.Formatter(
    '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
)
file_handler.setFormatter(formatter)

app.logger.addHandler(file_handler)
app.logger.setLevel(logging.INFO)

# Log security events
logger.warning(f"Failed login attempt: {username}")
logger.info(f"Contact form submitted by: {email}")
logger.error(f"Database error: {error}")
```

---

## 8. Secrets Management

### Using Environment Variables

```bash
# .env file (NEVER commit this)
SECRET_KEY=your-128-bit-secret-key
DATABASE_URL=postgresql://user:password@host/db
SENDGRID_API_KEY=your-api-key
AWS_ACCESS_KEY=your-key
AWS_SECRET_KEY=your-secret
```

### Loading Secrets

```python
import os
from dotenv import load_dotenv

load_dotenv()

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
db_url = os.getenv('DATABASE_URL')
sendgrid_key = os.getenv('SENDGRID_API_KEY')
```

---

## 9. Production Deployment Security

### SSL/TLS Certificate

```python
# Ensure HTTPS redirect
@app.before_request
def enforce_https():
    if not request.is_secure and os.getenv('FLASK_ENV') == 'production':
        return redirect(request.url.replace('http://', 'https://'), code=301)
```

### CORS Configuration

```python
# Add to requirements.txt: flask-cors

from flask_cors import CORS

# Allow only trusted domains
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://m6r.site", "https://www.m6r.site"],
        "methods": ["GET", "POST"]
    }
})
```

---

## 10. Dependency Security

### Check for Vulnerabilities

```bash
# Install and run safety check
pip install safety
safety check

# Or use pip-audit
pip install pip-audit
pip-audit
```

### Keep Dependencies Updated

```bash
# Check for outdated packages
pip list --outdated

# Update all packages
pip install --upgrade pip
pip install --upgrade -r requirements.txt
```

---

## 11. Backup & Disaster Recovery

### Database Backups

```bash
# PostgreSQL backup
pg_dump m6rdb > backup_$(date +%Y%m%d_%H%M%S).sql

# Automated daily backup (cron)
0 2 * * * /usr/local/bin/backup_db.sh
```

### File Backups

```bash
# Backup uploaded files to cloud storage
aws s3 sync /var/www/uploads s3://m6r-backups/uploads/
```

---

## 12. Performance Metrics

### Page Speed Targets
- First Contentful Paint (FCP): < 1.5s
- Largest Contentful Paint (LCP): < 2.5s
- Time to Interactive (TTI): < 3.5s
- Total Blocking Time (TBT): < 150ms

### Load Testing

```bash
# Using Apache Bench
ab -n 1000 -c 100 https://m6r.site/

# Using Locust
pip install locust
locust -f locustfile.py
```

---

## 13. Web Application Firewall

### ModSecurity Rules

```
# Example WAF rules to block common attacks
SecRule ARGS "@rx (?:union|select|insert|update|delete)" "id:1000,phase:2,deny"
SecRule HEADERS:User-Agent "@rx (sqlmap|nikto|nmap)" "id:1001,phase:1,deny"
```

---

## 14. Security Headers Explained

| Header | Purpose | Value |
|--------|---------|-------|
| `Strict-Transport-Security` | Force HTTPS | `max-age=31536000; includeSubDomains` |
| `X-Content-Type-Options` | Prevent MIME sniffing | `nosniff` |
| `X-Frame-Options` | Clickjacking protection | `DENY` |
| `Content-Security-Policy` | XSS protection | `default-src 'self'` |
| `X-XSS-Protection` | Browser XSS filter | `1; mode=block` |

---

## 15. Incident Response Plan

### Security Incident Checklist
- [ ] Identify and isolate affected systems
- [ ] Log all actions taken
- [ ] Contact security team
- [ ] Notify affected users if needed
- [ ] Document incident
- [ ] Implement fixes
- [ ] Review and improve security

---

## Recommended Tools

### Security Scanning
- OWASP ZAP
- Burp Suite Community
- Snyk
- SonarQube

### Monitoring
- DataDog
- New Relic
- Sentry
- Prometheus

### Testing
- Postman
- Jest
- Selenium
- Locust

---

## Compliance Checklist

- [ ] GDPR compliant (if EU users)
- [ ] CCPA compliant (if California users)
- [ ] PCI-DSS (if handling payments)
- [ ] ISO 27001 (if needed)
- [ ] SOC 2 Type II (if B2B SaaS)

---

## Further Reading

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Flask Security Best Practices](https://flask.palletsprojects.com/security/)
- [Django Security Documentation](https://docs.djangoproject.com/en/stable/topics/security/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

---

**Last Updated**: February 7, 2026
**Next Review**: February 7, 2027
