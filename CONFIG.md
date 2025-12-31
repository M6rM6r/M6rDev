# M6r Portfolio Configuration

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```
FLASK_ENV=production
DEBUG=False
SECRET_KEY=your-secret-key-here
```

## Database Configuration

Currently uses JSON files for persistence:
- `contacts.json` - Contact form submissions
- `newsletter.json` - Newsletter subscriptions

To enable SQLite database support, uncomment the database-related imports in `app.py` and migrate to use SQLAlchemy models.

## API Configuration

All APIs are RESTful and return JSON responses.

### Base URL
- Development: `http://localhost:5000`
- Production: `https://m6r.site`

### Authentication
Currently no authentication is required. Future versions may include API key management.

## Features Configuration

### Email Notifications
To enable email notifications for contact form submissions:
1. Set up SMTP credentials in `.env`
2. Implement Flask-Mail integration
3. Configure email templates

### CDN Configuration
Static assets can be served through a CDN:
1. Update CSS/JS file paths to CDN URLs
2. Configure cache headers in Flask
3. Set up invalidation rules

## Customization

### Color Scheme
Update these CSS variables in `static/css/style.css`:
- `--primary-green: #00ff41`
- `--purple-accent: #6600ff`
- `--dark-bg: #000000`

### Portfolio Content
Edit `PORTFOLIO` dictionary in `app.py` to customize:
- Personal information
- Skills and experience
- Projects and case studies
- Services and pricing
- Testimonials and FAQ

## Performance Optimization

### Caching
Implement Redis or Memcached for:
- API response caching
- Session management
- Rate limiting

### Asset Optimization
- Minify CSS and JavaScript
- Optimize images with WebP format
- Enable GZIP compression

## Security

### Headers
- X-Content-Type-Options: nosniff
- X-Frame-Options: DENY
- X-XSS-Protection: 1; mode=block

### CORS
Currently allows all origins. Restrict in production:
```python
CORS(app, resources={r"/api/*": {"origins": ["https://m6r.site"]}})
```

### Rate Limiting
Configured via Flask-Limiter. Adjust limits in `app.py`:
```python
limiter.limit("100 per hour")
```
