# M6r.site IT Solutions - Deployment & Hosting Guide

**Date**: February 7, 2026  
**Status**: Ready for Production Deployment

---

## 📋 Table of Contents

1. [Quick Start](#quick-start)
2. [Hosting Options](#hosting-options)
3. [Heroku Deployment](#heroku-deployment)
4. [AWS Deployment](#aws-deployment)
5. [DigitalOcean Deployment](#digitalocean-deployment)
6. [Firebase Hosting](#firebase-hosting)
7. [Post-Deployment](#post-deployment)
8. [Monitoring & Maintenance](#monitoring--maintenance)

---

## 🚀 Quick Start

**Recommended for this project**: Heroku (easiest) or DigitalOcean (best value)

### Prerequisites
- Git installed
- GitHub account
- Hosting account (choice of platform)
- Domain name (optional, can use subdomain)

---

## 🏠 Hosting Options Comparison

| Platform | Cost | Ease | Performance | Best For |
|----------|------|------|-------------|----------|
| **Heroku** | $7-50/mo | ⭐⭐⭐⭐⭐ | Good | Quick deployment |
| **DigitalOcean** | $4-12/mo | ⭐⭐⭐⭐ | Excellent | Scalable, reliable |
| **AWS** | $0.50-100+/mo | ⭐⭐⭐ | Excellent | Enterprise, complex |
| **Google Cloud** | $1-200+/mo | ⭐⭐⭐ | Excellent | Big projects |
| **Firebase** | $0.50-100+/mo | ⭐⭐⭐⭐⭐ | Good | Full-stack apps |

---

## ⚡ Heroku Deployment (EASIEST)

### Step 1: Install Heroku CLI
```bash
# macOS
brew tap heroku/brew && brew install heroku

# Windows - Download from https://devcenter.heroku.com/articles/heroku-cli

# Verify installation
heroku --version
```

### Step 2: Login to Heroku
```bash
heroku login
# Opens browser to authenticate
```

### Step 3: Create requirements.txt
```bash
pip freeze > requirements.txt
```

**Your requirements.txt should contain:**
```
Flask==2.3.0
Flask-Limiter==3.3.1
Flask-Compress==1.13
python-dotenv==1.0.0
gunicorn==20.1.0
```

### Step 4: Create Procfile
```bash
cat > Procfile << EOF
web: gunicorn app:app
EOF
```

### Step 5: Create .gitignore
```bash
cat > .gitignore << EOF
*.pyc
__pycache__/
.env
venv/
.DS_Store
*.log
contacts.json
newsletter.json
EOF
```

### Step 6: Create runtime.txt (Python version)
```bash
cat > runtime.txt << EOF
python-3.11.0
EOF
```

### Step 7: Initialize Git & Deploy
```bash
# Initialize git (if not already)
git init
git add .
git commit -m "Initial commit: M6r.site deployment ready"

# Create Heroku app
heroku create m6r-site  # Replace with your app name

# Set environment variables
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=your-secret-key-here

# Deploy
git push heroku main  # or master

# View logs
heroku logs --tail
```

### Step 8: Verify Deployment
```bash
heroku open
# Opens your app in browser
```

**Your app is now live at**: `https://m6r-site.herokuapp.com`

---

## 💻 DigitalOcean Deployment (RECOMMENDED)

### Step 1: Create DigitalOcean Account
- Sign up at https://digitalocean.com
- Get $200 credit for 60 days (free trial)

### Step 2: Create a Droplet
```
1. Click "Create" → "Droplets"
2. Choose:
   - Image: Ubuntu 22.04 LTS
   - Plan: Basic ($4-6/mo)
   - Region: Closest to you
   - Authentication: SSH key (recommended)
3. Click "Create Droplet"
```

### Step 3: SSH into Droplet
```bash
# Copy IP from DigitalOcean dashboard
ssh root@your_droplet_ip

# Update system
apt update && apt upgrade -y
```

### Step 4: Install Dependencies
```bash
# Install Python, pip, git
apt install -y python3 python3-pip python3-venv git nginx

# Create app directory
mkdir -p /var/www/m6r-site
cd /var/www/m6r-site

# Clone repository
git clone <your-repo-url> .
```

### Step 5: Setup Python Environment
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
pip install gunicorn
```

### Step 6: Create Systemd Service
```bash
cat > /etc/systemd/system/m6r-site.service << EOF
[Unit]
Description=M6r.site Flask Application
After=network.target

[Service]
User=root
WorkingDirectory=/var/www/m6r-site
ExecStart=/var/www/m6r-site/venv/bin/gunicorn --workers 4 --bind 127.0.0.1:5000 app:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Enable and start service
systemctl enable m6r-site
systemctl start m6r-site
systemctl status m6r-site
```

### Step 7: Configure Nginx
```bash
cat > /etc/nginx/sites-available/m6r-site << EOF
server {
    listen 80;
    server_name m6r.site www.m6r.site;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }

    location /static/ {
        alias /var/www/m6r-site/static/;
    }
}
EOF

# Enable site
ln -s /etc/nginx/sites-available/m6r-site /etc/nginx/sites-enabled/
rm /etc/nginx/sites-enabled/default

# Test and restart nginx
nginx -t
systemctl restart nginx
```

### Step 8: Setup SSL with Let's Encrypt
```bash
# Install certbot
apt install -y certbot python3-certbot-nginx

# Get certificate
certbot certonly --nginx -d m6r.site -d www.m6r.site

# Update nginx config to use SSL
cat > /etc/nginx/sites-available/m6r-site << EOF
server {
    listen 80;
    server_name m6r.site www.m6r.site;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name m6r.site www.m6r.site;

    ssl_certificate /etc/letsencrypt/live/m6r.site/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/m6r.site/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static/ {
        alias /var/www/m6r-site/static/;
    }
}
EOF

# Restart nginx
systemctl restart nginx
```

### Step 9: Setup Auto-Renewal
```bash
# Test renewal
certbot renew --dry-run

# Enable auto-renewal (already enabled by default)
systemctl enable certbot.timer
```

### Step 10: Setup Database Backups
```bash
# Create backup script
cat > /var/www/m6r-site/backup.sh << 'EOF'
#!/bin/bash
BACKUP_DIR="/var/backups/m6r-site"
mkdir -p $BACKUP_DIR
cp /var/www/m6r-site/contacts.json $BACKUP_DIR/contacts-$(date +%Y%m%d-%H%M%S).json
cp /var/www/m6r-site/newsletter.json $BACKUP_DIR/newsletter-$(date +%Y%m%d-%H%M%S).json
EOF

chmod +x /var/www/m6r-site/backup.sh

# Add to crontab (daily at 2 AM)
crontab -e
# Add line: 0 2 * * * /var/www/m6r-site/backup.sh
```

---

## 🔥 AWS Deployment

### Option A: EC2 (Similar to DigitalOcean)
```bash
# 1. Create EC2 instance (Ubuntu 22.04)
# 2. Follow DigitalOcean steps 4-10
```

### Option B: Elastic Beanstalk (Easier)
```bash
# Install EB CLI
pip install awsebcli

# Initialize EB
eb init -p python-3.11 m6r-site

# Create environment
eb create m6r-prod

# Deploy
git add .
git commit -m "Deploy to EB"
eb deploy

# Open app
eb open
```

---

## 🔥 Firebase Hosting

### Step 1: Install Firebase CLI
```bash
npm install -g firebase-tools
firebase login
```

### Step 2: Initialize Firebase
```bash
firebase init hosting
# Choose: Build folder = static
# Configure rewrites for Flask
```

### Step 3: Deploy Backend to Cloud Functions
```bash
firebase init functions
# Deploy Python Flask app as Cloud Function
```

---

## 📝 Post-Deployment Checklist

After deployment to any platform:

```
□ Domain configured
□ SSL/HTTPS working
□ Custom email configured
□ Database connected
□ API endpoints tested
□ Contact form working
□ Newsletter signup working
□ Analytics configured
□ Monitoring alerts set
□ Backups scheduled
□ Health check passing
□ Error logging active
□ Performance acceptable
□ All pages accessible
□ Mobile responsive
□ SEO checklist
```

---

## 📊 Monitoring & Maintenance

### Health Checks
```bash
# Test API health
curl https://m6r.site/api/health

# Expected response:
# {"status": "healthy", "timestamp": "...", "version": "1.0.0"}
```

### View Logs

**Heroku**:
```bash
heroku logs --tail
```

**DigitalOcean**:
```bash
# SSH into droplet
ssh root@your_ip
journalctl -u m6r-site -f
```

### Monitor Performance

**DigitalOcean Monitoring**:
```bash
# Dashboard shows CPU, RAM, Disk usage
# Available in DigitalOcean Control Panel
```

**Application Monitoring**:
```bash
# Monitor key metrics:
- Page load time
- API response time
- Error rate
- Database queries
- Request count
```

---

## 🚨 Troubleshooting

### Issue: App crashes after deployment

**Solution**:
```bash
# Check logs
heroku logs --tail  # Heroku
journalctl -u m6r-site -f  # DigitalOcean

# Redeploy
git push heroku main
# or
git push && eb deploy
```

### Issue: Static files not loading

**Solution**:
```bash
# Ensure static files are served
# DigitalOcean: Add to nginx config
location /static/ {
    alias /var/www/m6r-site/static/;
}

# Heroku: Collect static
python manage.py collectstatic
```

### Issue: Database connection error

**Solution**:
```bash
# Check DATABASE_URL
heroku config:get DATABASE_URL  # Heroku
echo $DATABASE_URL  # DigitalOcean

# Update .env
nano /var/www/m6r-site/.env
```

### Issue: Email not sending

**Solution**:
```bash
# Configure email provider
# Options:
# - SendGrid
# - Mailgun
# - AWS SES

# Set credentials
heroku config:set SENDGRID_API_KEY=your_key
```

---

## 🔐 Production Security

### Environment Setup
```bash
# Create .env.production
SECRET_KEY=your-production-secret-key-min-32-chars
FLASK_ENV=production
DATABASE_URL=postgresql://user:pass@host/db
SENDGRID_API_KEY=your-api-key

# Never commit .env
git add .gitignore
echo ".env*" >> .gitignore
```

### SSL/HTTPS
```bash
# Verify SSL
curl -I https://m6r.site
# Should show: HTTP/2 200 or similar
```

### Security Headers
```bash
# Already configured in app.py
# Verify headers
curl -I https://m6r.site | grep -E "Strict-Transport|X-Frame|X-Content"
```

---

## 📈 Scaling Tips

### If traffic increases:

**Heroku**:
```bash
# Scale dyos
heroku ps:scale web=2
```

**DigitalOcean**:
```bash
# Resize droplet
# Or use Load Balancer + multiple droplets
```

**AWS**:
```bash
# Use Auto Scaling Group
# Or Elastic Beanstalk auto-scaling
```

---

## 💰 Cost Estimates (Monthly)

| Platform | Min Cost | Features |
|----------|----------|----------|
| Heroku | $7 | Simple, automatic |
| DigitalOcean | $4 | Full control, cheaper |
| AWS | $5+ | Pay-per-use, complex |
| Firebase | Free | Limited usage |

---

## 📞 Support Resources

- **Heroku**: https://devcenter.heroku.com/
- **DigitalOcean**: https://www.digitalocean.com/docs/
- **AWS**: https://docs.aws.amazon.com/
- **Firebase**: https://firebase.google.com/docs/

---

## ✅ Deployment Readiness Checklist

Before deploying:

- [ ] requirements.txt updated
- [ ] Procfile created (Heroku)
- [ ] runtime.txt created
- [ ] .gitignore configured
- [ ] .env file set up locally
- [ ] All tests passing
- [ ] No hardcoded secrets
- [ ] Database ready
- [ ] Email service configured
- [ ] Domain ready
- [ ] SSL certificate obtained
- [ ] Health check endpoint working
- [ ] Logging configured
- [ ] Error handling complete
- [ ] Analytics setup
- [ ] Backups configured
- [ ] Monitoring alerts set
- [ ] Documentation updated

---

## 🎯 Next Steps

1. **Choose Platform**: 
   - **Easiest**: Heroku
   - **Best Value**: DigitalOcean
   - **Most Control**: AWS

2. **Follow Deployment Guide**: Choose your platform above

3. **Test Deployment**: Verify all features work

4. **Setup Monitoring**: Monitor performance & errors

5. **Configure Updates**: Set up automatic deployments

---

## 📝 Deployment Commands Reference

### Heroku
```bash
heroku create app-name
heroku config:set VAR=value
git push heroku main
heroku logs --tail
```

### DigitalOcean
```bash
ssh root@ip
git clone repo
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
systemctl start m6r-site
```

### AWS EB
```bash
eb init
eb create
eb deploy
eb logs
```

---

**Status**: 🟢 Ready to Deploy  
**Recommended**: DigitalOcean for best value  
**Timeline**: 30 minutes to 2 hours depending on platform

---

*For continued support, contact: www@m6r.site*
