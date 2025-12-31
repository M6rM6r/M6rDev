# M6r Portfolio - Command Reference

## 🚀 Development & Deployment Commands

### Running the Application

#### Development Mode
```bash
cd "path\to\portfolio"
python app.py
```
Access at: http://localhost:5000

#### Production Mode (Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

#### Docker Compose
```bash
docker-compose up
```

#### Docker Standalone
```bash
docker build -t m6r-portfolio .
docker run -p 5000:5000 m6r-portfolio
```

---

## 🔧 Installation

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Install Specific Packages
```bash
pip install Flask==2.3.3
pip install gunicorn==21.2.0
pip install Flask-SQLAlchemy==3.0.5
```

---

## 📋 API Testing Commands

### Using curl

#### Get All Projects
```bash
curl http://localhost:5000/api/projects
```

#### Get All Skills
```bash
curl http://localhost:5000/api/skills
```

#### Get Pricing Plans
```bash
curl http://localhost:5000/api/pricing
```

#### Search Projects
```bash
curl "http://localhost:5000/api/search?q=python"
```

#### Filter Skills by Category
```bash
curl "http://localhost:5000/api/filter?category=Backend"
```

#### Submit Contact Form
```bash
curl -X POST http://localhost:5000/api/contact \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "message": "Hello!"
  }'
```

#### Subscribe to Newsletter
```bash
curl -X POST http://localhost:5000/api/newsletter \
  -H "Content-Type: application/json" \
  -d '{"email": "subscriber@example.com"}'
```

#### Get Analytics
```bash
curl http://localhost:5000/api/analytics
```

#### Export All Data
```bash
curl http://localhost:5000/api/admin/export > data.json
```

#### Health Check
```bash
curl http://localhost:5000/api/health
```

---

## 🐍 Python Commands

### Python Interactive Shell
```bash
python
>>> from app import app, PORTFOLIO
>>> print(PORTFOLIO['stats'])
>>> exit()
```

### Check Flask Version
```bash
python -c "import flask; print(flask.__version__)"
```

### Run Tests (if added)
```bash
python -m pytest
```

### Debug Mode
```bash
python -c "from app import app; app.run(debug=True, port=5001)"
```

---

## 🐳 Docker Commands

### Build Image
```bash
docker build -t m6r:latest .
```

### Run Container
```bash
docker run -p 5000:5000 m6r:latest
```

### Run with Volume Mount
```bash
docker run -p 5000:5000 -v $(pwd):/app m6r:latest
```

### View Logs
```bash
docker logs <container_id>
```

### Stop Container
```bash
docker stop <container_id>
```

### Compose Commands
```bash
docker-compose up                # Start services
docker-compose down              # Stop services
docker-compose logs -f           # View logs
docker-compose ps               # Show status
docker-compose restart          # Restart services
```

---

## 📝 File Management

### Create New Template
```bash
echo "" > templates/newpage.html
```

### Create Backup
```bash
zip -r backup_$(date +%Y%m%d).zip . -x ".git/*" ".venv/*"
```

### View Contact Submissions
```bash
cat contacts.json | python -m json.tool
```

### View Newsletter Subscribers
```bash
cat newsletter.json | python -m json.tool
```

### Clear Contact Data
```bash
rm contacts.json
```

---

## 🌐 Web Server Configuration

### Nginx Reverse Proxy
```nginx
server {
    listen 80;
    server_name m6r.site;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Apache Virtual Host
```apache
<VirtualHost *:80>
    ServerName m6r.site
    ProxyPreserveHost On
    ProxyPass / http://127.0.0.1:5000/
    ProxyPassReverse / http://127.0.0.1:5000/
</VirtualHost>
```

---

## 📊 Monitoring & Logs

### View Application Logs
```bash
tail -f app.log
```

### Monitor Port Usage
```bash
netstat -tulnp | grep 5000      # Linux/Mac
netstat -ano | findstr :5000     # Windows
```

### Check Running Processes
```bash
ps aux | grep python             # Linux/Mac
tasklist | findstr python.exe    # Windows
```

### Monitor CPU/Memory
```bash
top -p $(pgrep -f "app.py")      # Linux/Mac
taskmgr                          # Windows
```

---

## 🔐 Security Commands

### Generate Secret Key
```python
python -c "import secrets; print(secrets.token_hex(32))"
```

### Set Environment Variables
```bash
# Linux/Mac
export FLASK_ENV=production
export SECRET_KEY=your_secret_key

# Windows
setx FLASK_ENV production
setx SECRET_KEY your_secret_key
```

### Test HTTPS Locally
```bash
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365
```

---

## 🧪 Testing Commands

### Test Homepage
```bash
curl -I http://localhost:5000/
```

### Test All Pages
```bash
for page in about services pricing case-studies faq blog contact; do
  echo "Testing /$page"
  curl -I http://localhost:5000/$page
done
```

### Load Testing
```bash
# Using Apache Bench
ab -n 100 -c 10 http://localhost:5000/

# Using wrk (if installed)
wrk -t4 -c100 -d30s http://localhost:5000/
```

---

## 📦 Deployment Commands

### Deploy to Heroku
```bash
heroku create m6r-portfolio
git push heroku main
heroku open
```

### Deploy to DigitalOcean
```bash
ssh root@your_server
cd /var/www
git clone your_repo
cd m6r-portfolio
pip install -r requirements.txt
gunicorn -w 4 -b 0.0.0.0:5000 app:app &
```

### Deploy to AWS
```bash
aws s3 sync . s3://m6r-portfolio --exclude ".git/*"
aws eb create m6r-env
aws eb deploy
```

---

## 🔄 Git Commands

### Initial Setup
```bash
git init
git add .
git commit -m "Initial commit: M6r Portfolio v1.0.0"
git branch -M main
git remote add origin https://github.com/yourusername/m6r-portfolio.git
git push -u origin main
```

### Regular Updates
```bash
git add .
git commit -m "Update: Added new features"
git push origin main
```

### View History
```bash
git log --oneline
git diff HEAD~1
```

---

## 🧹 Cleanup Commands

### Remove Python Cache
```bash
find . -type d -name __pycache__ -exec rm -r {} +
find . -type f -name "*.pyc" -delete
```

### Remove Virtual Environment
```bash
rm -rf .venv/
```

### Clean Docker Images
```bash
docker prune -a
docker system prune -a
```

### Remove Old Files
```bash
rm -f *.log
rm -f *.bak
```

---

## 🆘 Troubleshooting Commands

### Check Python Version
```bash
python --version
python3 --version
```

### Check installed Packages
```bash
pip list
pip freeze
```

### Verify Module Imports
```bash
python -c "import flask; print('Flask OK')"
python -c "from app import app; print('App OK')"
```

### Port Already in Use
```bash
# Linux/Mac - Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Windows - Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### Reset Database
```bash
rm contacts.json newsletter.json
```

### Debug Mode
```bash
export FLASK_DEBUG=1
python app.py
```

---

## 📱 Development Tools

### Browser DevTools
- F12 or Ctrl+Shift+I - Open DevTools
- Ctrl+Shift+E - Console
- Ctrl+Shift+I - Inspect Elements

### API Testing Tools
- Postman - GUI API testing
- Insomnia - API client
- Thunder Client - VS Code extension
- REST Client - VS Code extension

### Code Editor
- VS Code: `code .`
- PyCharm: `charm .`
- Sublime Text: `subl .`

---

## 📚 Documentation Commands

### Generate Requirements
```bash
pip freeze > requirements.txt
```

### Create Documentation
```bash
# Extract API endpoints
grep -n "@app.route" app.py > endpoints.txt

# Count lines of code
wc -l app.py templates/*.html static/css/style.css
```

### View File Stats
```bash
cloc .  # If cloc installed
```

---

## 🎯 Quick Reference

```bash
# Development
python app.py

# Production
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Docker
docker-compose up

# Install deps
pip install -r requirements.txt

# View data
cat contacts.json | python -m json.tool

# Test API
curl http://localhost:5000/api/health

# Export data
curl http://localhost:5000/api/admin/export > export.json
```

---

**Remember**: Always check documentation and test commands before running in production!
