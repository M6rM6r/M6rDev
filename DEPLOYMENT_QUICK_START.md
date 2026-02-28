# 🚀 DEPLOYMENT QUICK START - M6r.site IT Solutions

**Save this for later reference!**

---

## ⚡ 3-MINUTE QUICK START

### Choose Your Platform:
- **Heroku** (Easiest) → [Follow Heroku Steps](#heroku-quick)
- **DigitalOcean** (Best Value) → [Follow DO Steps](#digitalocean-quick)
- **AWS** (Most Powerful) → [Follow AWS Steps](#aws-quick)

---

## <a id="heroku-quick"></a>🔵 HEROKU (5 Steps)

```bash
# 1. Install Heroku CLI
brew install heroku  # macOS
# or download from heroku.com/cli

# 2. Create files in your project
echo "web: gunicorn app:app" > Procfile
echo "python-3.11.0" > runtime.txt
pip freeze > requirements.txt

# 3. Login & create app
heroku login
heroku create m6r-site

# 4. Deploy
git push heroku main

# 5. View your app
heroku open
```

**Result**: Your app is live at `https://m6r-site.herokuapp.com`

---

## <a id="digitalocean-quick"></a>🌊 DIGITALOCEAN (10 Minutes)

```bash
# 1. Sign up at digitalocean.com
# 2. Create Droplet (Ubuntu 22.04, $4-6/mo)
# 3. SSH in
ssh root@your_droplet_ip

# 4. Install dependencies
apt update && apt upgrade -y
apt install -y python3 python3-pip python3-venv git nginx certbot

# 5. Clone & setup
cd /var/www
git clone <your-repo-url> m6r-site
cd m6r-site
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn

# 6. Configure (use deployment guide)
# See DEPLOYMENT_GUIDE.md Step 6-10

# Result: Your app is live at https://your-domain.com
```

---

## <a id="aws-quick"></a>☁️ AWS (15 Minutes)

```bash
# Option 1: Elastic Beanstalk (Easiest)
pip install awsebcli
eb init -p python-3.11 m6r-site
eb create m6r-prod
git push && eb deploy

# Option 2: EC2 (Like DigitalOcean)
# Follow DigitalOcean steps on EC2 instance
```

---

## 📋 Pre-Deployment Checklist

Before deploying, ensure you have:

```
□ GitHub/Git repo with all code
□ requirements.txt created
□ .gitignore configured
□ .env file with secrets (NOT committed)
□ Procfile (if Heroku)
□ runtime.txt (if Heroku)
□ Domain name (optional, can use free subdomain)
□ All tests passing locally
```

---

## 🔑 Essential Environment Variables

Create .env file (NEVER commit this):

```
FLASK_ENV=production
SECRET_KEY=your-secret-key-here-at-least-32-chars
DATABASE_URL=postgresql://user:password@host/dbname
SENDGRID_API_KEY=your-sendgrid-key
```

---

## 🧪 Test Deployment

After deploying:

```bash
# Test API is working
curl https://your-domain.com/api/health
# Should return: {"status": "healthy", ...}

# Test contact form
curl -X POST https://your-domain.com/api/contact \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@example.com","message":"Test message here"}'

# Check SSL
curl -I https://your-domain.com
# Should show "HTTP/2 200" or similar
```

---

## 🚨 Common Issues & Fixes

| Problem | Solution |
|---------|----------|
| 502 Bad Gateway | Check `gunicorn` is running; see logs |
| Static files not loading | Ensure `nginx` configured correctly (DO) |
| Database connection error | Check DATABASE_URL environment variable |
| SSL certificate error | Run certbot renew (DigitalOcean) |
| App crashes | Check logs: `heroku logs --tail` or `journalctl -u m6r-site -f` |

---

## 📊 Monitor After Deploy

### Heroku
```bash
heroku logs --tail        # View live logs
heroku ps                 # Check status
heroku config             # View environment vars
```

### DigitalOcean
```bash
ssh root@your_ip
journalctl -u m6r-site -f  # View app logs
systemctl status m6r-site  # Check service status
```

---

## 💾 Backup Before Deploy

```bash
# Backup your local database
cp contacts.json contacts.json.backup-$(date +%Y%m%d)
cp newsletter.json newsletter.json.backup-$(date +%Y%m%d)

# Keep copies safe
```

---

## 🎯 Deployment Timeline

| Platform | Time | Cost |
|----------|------|------|
| Heroku | 5 min | $7/mo |
| DigitalOcean | 30 min | $4/mo |
| AWS EB | 15 min | $5+/mo |

---

## 📖 Full Guides

For detailed instructions, see:
- **DEPLOYMENT_GUIDE.md** - Complete step-by-step
- **SECURITY_AND_PERFORMANCE.md** - Security setup
- **QA_TESTING_GUIDE.md** - Testing before deploy

---

## 🆘 Need Help?

1. **Check Logs**: 
   - Heroku: `heroku logs --tail`
   - DigitalOcean: `journalctl -u m6r-site -f`

2. **Review DEPLOYMENT_GUIDE.md** - Full troubleshooting section

3. **Contact Support**:
   - Email: www@m6r.site
   - Phone: +966 559 707 955

---

## ✅ Post-Deployment

After successful deployment:

```
□ Test all endpoints working
□ Contact form receiving emails
□ Newsletter signup working
□ Analytics installed
□ SSL/HTTPS working
□ Set up monitoring alerts
□ Schedule regular backups
□ Document deployment details
□ Team notified of live URL
```

---

## 🚀 YOU'RE READY TO DEPLOY!

**Next Steps:**
1. Choose your platform (recommend: DigitalOcean)
2. Follow the Quick Start above
3. Refer to DEPLOYMENT_GUIDE.md for details
4. Test thoroughly after deployment
5. Set up monitoring & backups

---

**Status**: 🟢 Ready to Deploy  
**Estimated Time**: 5-30 minutes  
**Difficulty**: Easy to Medium

---

*Save this file and come back to it anytime you need to deploy!*

**Generated**: February 7, 2026
