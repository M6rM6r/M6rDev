# 🔥 Firebase Deployment Guide for M6r Portfolio

## Overview
Deploy your Flask portfolio to Firebase Hosting with Google Cloud Run backend at **m6r.site**

## Prerequisites

### 1. Install Firebase CLI
```powershell
npm install -g firebase-tools
```

### 2. Install Google Cloud SDK
Download and install from: https://cloud.google.com/sdk/docs/install

### 3. Verify Installations
```powershell
firebase --version
gcloud --version
```

## Deployment Steps

### Step 1: Firebase Login
```powershell
firebase login
```
- Opens browser for Google account authentication
- Select your Google account

### Step 2: Create/Link Firebase Project
```powershell
# Option A: Create new project
firebase projects:create m6r-site

# Option B: Use existing project
firebase use --add
# Then select your project and enter alias: default
```

### Step 3: Initialize Firebase
```powershell
firebase init hosting
```
When prompted:
- **Public directory**: Enter `static` (for static files)
- **Configure as single-page app**: No
- **Set up automatic builds**: No
- **Overwrite existing files**: No

### Step 4: Enable Google Cloud Run
```powershell
# Set your Google Cloud project
gcloud config set project m6r-site

# Enable required APIs
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable containerregistry.googleapis.com
```

### Step 5: Deploy to Cloud Run
```powershell
# Build and deploy with one command
gcloud run deploy m6r-portfolio `
  --source . `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --port 5000 `
  --memory 512Mi `
  --max-instances 10
```

**Note the Cloud Run URL** from the output (e.g., https://m6r-portfolio-xxxxx-uc.a.run.app)

### Step 6: Update Firebase Configuration
After Cloud Run deployment, update `.firebaserc` if needed:
```json
{
  "projects": {
    "default": "your-actual-project-id"
  }
}
```

### Step 7: Deploy to Firebase Hosting
```powershell
firebase deploy --only hosting
```

### Step 8: Connect Custom Domain
```powershell
firebase hosting:channel:deploy live
```

Then in Firebase Console:
1. Go to Hosting → Add custom domain
2. Enter: **m6r.site**
3. Follow DNS verification steps
4. Add these DNS records at your domain registrar:

```
Type: A
Name: @
Value: [Firebase IP addresses provided]

Type: A  
Name: www
Value: [Firebase IP addresses provided]

Type: TXT
Name: @
Value: [Verification code provided]
```

## Quick Deploy Commands

### Full Deployment (Cloud Run + Hosting)
```powershell
# 1. Deploy backend to Cloud Run
gcloud run deploy m6r-portfolio --source . --platform managed --region us-central1 --allow-unauthenticated --port 5000

# 2. Deploy hosting
firebase deploy --only hosting
```

### Update Only Code
```powershell
gcloud run deploy m6r-portfolio --source . --platform managed --region us-central1
```

### Update Only Static Files
```powershell
firebase deploy --only hosting
```

## Environment Variables

### Set Cloud Run Environment Variables
```powershell
gcloud run services update m6r-portfolio `
  --region us-central1 `
  --set-env-vars="FLASK_ENV=production,SECRET_KEY=your-secret-key"
```

### View Current Environment
```powershell
gcloud run services describe m6r-portfolio --region us-central1
```

## Monitoring & Logs

### View Cloud Run Logs
```powershell
gcloud run services logs read m6r-portfolio --region us-central1 --limit 50
```

### Stream Live Logs
```powershell
gcloud run services logs tail m6r-portfolio --region us-central1
```

### Firebase Hosting Logs
Access via Firebase Console → Hosting → Usage

## Domain Configuration

### DNS Setup for m6r.site
At your domain registrar (Namecheap, GoDaddy, etc.):

1. **For Firebase Hosting:**
```
A Record:
Host: @
Value: 151.101.1.195, 151.101.65.195

CNAME Record:
Host: www
Value: m6r-site.web.app
```

2. **SSL Certificate:**
Firebase automatically provisions SSL/TLS certificates (Let's Encrypt)

## Troubleshooting

### Cloud Run Won't Start
```powershell
# Check logs
gcloud run services logs read m6r-portfolio --region us-central1

# Common fix: Ensure PORT environment variable is used
# Update app.py to use: port = int(os.environ.get('PORT', 5000))
```

### Firebase Hosting 404s
```powershell
# Verify rewrites in firebase.json
# Ensure Cloud Run service ID matches: "m6r-portfolio"
# Re-deploy hosting
firebase deploy --only hosting --force
```

### Domain Not Connecting
- Wait 24-48 hours for DNS propagation
- Verify DNS records with: `nslookup m6r.site`
- Check Firebase Console → Hosting → Domain status

### Memory Errors
```powershell
# Increase Cloud Run memory
gcloud run services update m6r-portfolio --region us-central1 --memory 1Gi
```

## Cost Optimization

### Cloud Run Pricing (Generous Free Tier)
- 2 million requests/month FREE
- 360,000 GB-seconds memory FREE
- 180,000 vCPU-seconds FREE
- After free tier: ~$0.40 per million requests

### Firebase Hosting Pricing
- 10 GB storage FREE
- 360 MB/day transfer FREE (10 GB/month)
- After free tier: $0.026/GB storage, $0.15/GB transfer

### Reduce Costs
```powershell
# Set min instances to 0 (scale to zero)
gcloud run services update m6r-portfolio --region us-central1 --min-instances 0

# Reduce max instances
gcloud run services update m6r-portfolio --region us-central1 --max-instances 5
```

## Security

### Add HTTPS Headers
Already configured in `firebase.json` headers section

### Enable Cloud Armor (DDoS Protection)
```powershell
gcloud compute security-policies create m6r-policy
gcloud compute security-policies rules create 1000 --security-policy m6r-policy --expression "true" --action "allow"
```

### Set up IAM Permissions
```powershell
gcloud projects add-iam-policy-binding m6r-site --member="user:your-email@gmail.com" --role="roles/run.admin"
```

## Continuous Deployment

### GitHub Actions (Optional)
Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy to Firebase
on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Deploy to Cloud Run
        uses: google-github-actions/deploy-cloudrun@v0
        with:
          service: m6r-portfolio
          region: us-central1
          source: ./
      
      - name: Deploy to Firebase Hosting
        uses: FirebaseExtended/action-hosting-deploy@v0
        with:
          repoToken: '${{ secrets.GITHUB_TOKEN }}'
          firebaseServiceAccount: '${{ secrets.FIREBASE_SERVICE_ACCOUNT }}'
          channelId: live
          projectId: m6r-site
```

## Rollback

### Rollback Cloud Run
```powershell
# List revisions
gcloud run revisions list --service m6r-portfolio --region us-central1

# Rollback to specific revision
gcloud run services update-traffic m6r-portfolio --region us-central1 --to-revisions REVISION-NAME=100
```

### Rollback Firebase Hosting
```powershell
firebase hosting:rollback
```

## Verification

After deployment, verify:
1. ✅ https://m6r.site loads correctly
2. ✅ All pages accessible (Home, About, Services, etc.)
3. ✅ Contact form submits successfully
4. ✅ Static assets load (CSS, JS, images)
5. ✅ HTTPS certificate is valid
6. ✅ Mobile responsive design works
7. ✅ Admin dashboard accessible at /admin
8. ✅ API endpoints respond at /api/*

## Support Commands

### Check Service Status
```powershell
gcloud run services describe m6r-portfolio --region us-central1
```

### List All Cloud Run Services
```powershell
gcloud run services list
```

### Delete Service (if needed)
```powershell
gcloud run services delete m6r-portfolio --region us-central1
```

### Firebase Project Info
```powershell
firebase projects:list
firebase use
```

## Next Steps After Deployment

1. **Set Up Monitoring**: Enable Cloud Monitoring in Google Cloud Console
2. **Configure Alerts**: Set up alerts for errors, latency, costs
3. **Enable Cloud CDN**: Speed up static asset delivery globally
4. **Set Up Backups**: Export contacts.json and newsletter.json regularly
5. **Analytics**: Add Google Analytics to track visitors
6. **SEO**: Submit sitemap to Google Search Console

## Quick Reference

| Action | Command |
|--------|---------|
| Deploy Everything | `gcloud run deploy m6r-portfolio --source . && firebase deploy` |
| View Logs | `gcloud run services logs read m6r-portfolio --region us-central1` |
| Update Env Vars | `gcloud run services update m6r-portfolio --set-env-vars="KEY=value"` |
| Check Status | `gcloud run services describe m6r-portfolio --region us-central1` |
| Rollback | `firebase hosting:rollback` |

---

**Your Portfolio URL**: https://m6r.site
**Cloud Run URL**: https://m6r-portfolio-[hash].run.app
**Firebase Console**: https://console.firebase.google.com/project/m6r-site

🎉 **Deployment Complete!** Your portfolio is now live on Firebase infrastructure with Google Cloud Run backend.
