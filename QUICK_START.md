# M6r Portfolio - Quick Start Guide

## 🎯 What You Have

A complete, professional portfolio website for m6r.site with:
- 8 fully functional web pages
- 28+ API endpoints
- Admin analytics dashboard
- Contact & newsletter management
- Search & filter capabilities
- Production-ready deployment

## ⚡ Quick Start

### 1. Run Locally (Development)
```bash
cd "c:\Users\x-noo\OneDrive\Desktop\ITLAB\Codes\PersonalProjectsToDo\Later1\New folder"
python app.py
```
Then visit: **http://localhost:5000**

### 2. Run with Docker
```bash
docker-compose up
```
Then visit: **http://localhost:5000**

### 3. Run Production (Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

---

## 📍 Pages Available

| Page | URL | Purpose |
|------|-----|---------|
| Home | `/` | Hero, services, portfolio, contact form |
| About | `/about` | Bio, skills, contact info |
| Services | `/services` | Detailed service offerings |
| Pricing | `/pricing` | Pricing plans & comparison |
| Case Studies | `/case-studies` | Real-world project results |
| FAQ | `/faq` | Frequently asked questions |
| Blog | `/blog` | Technical articles |
| Contact | `/contact` | Contact form & info |

---

## 🔌 Key API Endpoints

### Get Data
```
GET /api/projects           - Portfolio projects
GET /api/skills             - Skills with levels
GET /api/services           - Service offerings
GET /api/pricing            - Pricing plans
GET /api/testimonials       - Client testimonials
GET /api/case-studies       - Case studies
GET /api/faq                - FAQ items
```

### Submit Data
```
POST /api/contact           - Contact form submission
POST /api/newsletter        - Newsletter signup
```

### Search & Filter
```
GET /api/search?q=python              - Search projects/services/skills
GET /api/filter?category=Backend      - Filter skills by category
GET /api/categories                   - List all categories
```

### Analytics
```
GET /admin                  - Admin dashboard
GET /api/analytics          - Analytics summary
GET /api/admin/export       - Export all data
GET /api/health             - Health check
```

---

## 📂 File Structure

```
app.py                - Main Flask application
requirements.txt      - Python dependencies
Dockerfile           - Docker configuration
docker-compose.yml   - Docker Compose setup

templates/
  ├── base.html      - Master template
  ├── index.html     - Homepage
  ├── about.html     - About page
  ├── services.html  - Services
  ├── pricing.html   - Pricing
  ├── case-studies.html
  ├── faq.html
  ├── blog.html
  └── contact.html

static/
  ├── css/style.css  - All styling
  └── js/script.js   - Interactive features

contacts.json         - Contact submissions (auto-created)
newsletter.json       - Newsletter subscribers (auto-created)
```

---

## ⚙️ Customization

### Change Brand Name
Edit `PORTFOLIO` in `app.py`:
```python
'name': 'M6r',
'title': 'Softwares Production',
'email': 'contact@m6r.site',
```

### Change Colors
Edit CSS variables in `static/css/style.css`:
```css
:root {
    --primary-green: #00ff41;
    --purple-accent: #6600ff;
    --dark-bg: #000000;
}
```

### Add More Projects
Add to `PORTFOLIO['products']` in `app.py`:
```python
{
    'id': 6,
    'title': 'Your Project',
    'description': 'Description',
    'category': 'Web App',
    'image': 'https://via.placeholder.com/400x300',
    'link': '#',
    'tags': ['Technology']
}
```

### Modify Pricing
Edit `PORTFOLIO['pricing_plans']` in `app.py`

### Update Services
Edit `PORTFOLIO['services']` in `app.py`

---

## 🔐 Production Checklist

- [ ] Change `app.run(debug=False)` in app.py
- [ ] Set environment variables in .env
- [ ] Use gunicorn or similar WSGI server
- [ ] Configure domain/SSL
- [ ] Set up email notifications (optional)
- [ ] Configure database (optional)
- [ ] Set up monitoring/logging
- [ ] Deploy with Docker or direct server

---

## 📊 Admin Dashboard

Access: **http://localhost:5000/admin**

Shows:
- Total contacts
- Newsletter subscribers
- Projects/services/skills count
- Average client rating
- Recent submissions

Export data: **GET /api/admin/export**

---

## 🐛 Troubleshooting

### Port 5000 already in use
```bash
# Use different port
python -c "from app import app; app.run(port=5001)"
```

### Templates not found
Ensure `templates/` folder exists with all .html files

### CSS/JS not loading
Check that `static/` folder exists with `css/` and `js/` subfolders

### Contact form not working
Check that `contacts.json` has write permissions

---

## 📖 Documentation

- **PROJECT_SUMMARY.md** - Detailed project overview
- **API_DOCS.md** - Complete API reference
- **CONFIG.md** - Configuration guide
- **README.md** - Setup and features
- **Inline code comments** - Throughout all files

---

## 🚀 Deployment Options

### Option 1: Direct Server (Linux/macOS)
```bash
pip install -r requirements.txt
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Option 2: Docker
```bash
docker-compose up -d
```

### Option 3: Cloud Platforms
- **Heroku**: Add `Procfile` with: `web: gunicorn app:app`
- **PythonAnywhere**: Upload files and configure
- **AWS/Azure/Google Cloud**: Deploy Docker image

---

## 💡 Performance Tips

1. **Enable Caching**: Add Redis for API responses
2. **Use CDN**: Serve CSS/JS from CDN
3. **Minimize Images**: Optimize images before upload
4. **Enable Gzip**: Configure server compression
5. **Monitor Performance**: Use tools like New Relic

---

## ✉️ Support

For questions about this portfolio:
- Review the API documentation (API_DOCS.md)
- Check configuration guide (CONFIG.md)
- Read project summary (PROJECT_SUMMARY.md)
- Review inline code comments

---

## 📝 License

This project is configured and ready for deployment.

---

**Status**: ✅ PRODUCTION READY
**Version**: 1.0.0
**Last Updated**: 2024
