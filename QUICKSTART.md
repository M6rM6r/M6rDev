# 🚀 Quick Start Guide - M6r Portfolio

## Installation (5 minutes)

### 1. Clone & Setup
```bash
cd "c:\Users\x-noo\OneDrive\Desktop\ITLAB\Codes\PersonalProjectsToDo\Later1\New folder"
python setup.py
```

### 2. Configure
Edit `.env` file:
```bash
SECRET_KEY=your-secret-key
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
ADMIN_EMAIL=admin@m6r.site
```

### 3. Run
```bash
python app.py
```

Visit: http://localhost:5000

---

## Common Commands

### Development
```bash
# Run with auto-reload
FLASK_DEBUG=True python app.py

# Run tests
python -m pytest test_app.py -v

# Check code quality
flake8 app.py --max-line-length=79
```

### Database
```bash
# Create tables
python init_db.py create

# Seed data
python init_db.py seed

# Backup
python init_db.py backup

# Reset (delete all data!)
python init_db.py reset
```

### Production
```bash
# Run with gunicorn (4 workers)
gunicorn -w 4 -b 0.0.0.0:8000 app:app

# With environment
FLASK_ENV=production gunicorn -w 4 app:app
```

---

## Project Structure

```
📁 Root
├── 🐍 app.py              # Main application
├── ⚙️ config.py           # Configuration
├── 🗄️ models.py           # Database models
├── 🔒 security.py         # Security utilities
├── 📧 email_service.py    # Email system
├── 🧪 test_app.py         # Unit tests
├── 🛠️ init_db.py          # Database CLI
├── 🚀 setup.py            # Setup script
├── 📦 requirements.txt    # Dependencies
└── 📚 IMPROVEMENTS.md     # Full documentation
```

---

## API Endpoints

### Public APIs
```
GET  /                      # Homepage
GET  /about                 # About page
GET  /services              # Services page
GET  /pricing               # Pricing page
GET  /contact               # Contact page

GET  /api/projects          # Get all projects
GET  /api/skills            # Get all skills
GET  /api/stats             # Get statistics
GET  /api/testimonials      # Get testimonials
GET  /api/services          # Get services
GET  /api/health            # Health check

POST /api/contact           # Submit contact form
POST /api/newsletter        # Subscribe to newsletter
```

### Admin APIs
```
GET  /admin                 # Admin dashboard
GET  /api/admin/export      # Export data
GET  /api/categories        # Get skill categories
```

---

## Testing

### Run All Tests
```bash
python -m pytest test_app.py -v
```

### With Coverage
```bash
python -m pytest test_app.py --cov=app --cov-report=html
```

### Specific Test
```bash
python -m pytest test_app.py::TestContactForm::test_contact_valid_submission -v
```

---

## Troubleshooting

### Issue: ModuleNotFoundError
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

### Issue: Database error
```bash
# Solution: Reset database
python init_db.py reset
```

### Issue: Email not sending
```bash
# Solution: Check .env file
# Ensure MAIL_USERNAME and MAIL_PASSWORD are set
# For Gmail, use App Password (not regular password)
```

### Issue: Port already in use
```bash
# Solution: Change port in .env
PORT=8080

# Or kill existing process (Windows)
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

---

## Key Features

✅ **PEP 8 Compliant** - Clean, professional code
✅ **Secure** - Input validation, XSS protection
✅ **Tested** - 80%+ code coverage
✅ **Database** - SQLAlchemy ORM
✅ **Email** - Automated notifications
✅ **Logging** - Error tracking
✅ **Config** - Environment-based settings
✅ **Production Ready** - Deployment ready

---

## Quick Tips

### 1. Check Logs
```bash
# View logs
tail -f app.log

# Or on Windows
Get-Content app.log -Tail 20 -Wait
```

### 2. Update Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### 3. Format Code
```bash
python -m black app.py
```

### 4. Security Check
```bash
pip install safety
safety check
```

---

## Support

📧 **Email**: contact@m6r.site
📚 **Full Docs**: See IMPROVEMENTS.md
🐛 **Issues**: Check app.log

---

**Version**: 2.0.0 | **Last Updated**: Dec 31, 2025
