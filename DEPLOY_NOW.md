# 🚀 Quick Deploy to m6r.site

## Run These Commands (Copy & Paste)

### 1️⃣ Install Tools (One-time setup)
```powershell
# Install Firebase CLI
npm install -g firebase-tools

# Install Google Cloud SDK
# Download from: https://cloud.google.com/sdk/docs/install
```

### 2️⃣ Login to Firebase
```powershell
firebase login
```

### 3️⃣ Login to Google Cloud
```powershell
gcloud auth login
gcloud config set project m6r-site
```

### 4️⃣ Enable APIs
```powershell
gcloud services enable run.googleapis.com cloudbuild.googleapis.com containerregistry.googleapis.com
```

### 5️⃣ Deploy Backend to Cloud Run
```powershell
gcloud run deploy m6r-portfolio --source . --platform managed --region us-central1 --allow-unauthenticated --port 5000 --memory 512Mi
```

### 6️⃣ Initialize Firebase (First time only)
```powershell
firebase init hosting
```
- Public directory: **static**
- Single-page app: **No**
- Automatic builds: **No**

### 7️⃣ Deploy to Firebase Hosting
```powershell
firebase deploy --only hosting
```

### 8️⃣ Connect m6r.site Domain

Go to Firebase Console:
1. Hosting → Add custom domain
2. Enter: **m6r.site**
3. Add DNS records at your registrar

---

## ✅ That's It!

Your portfolio will be live at:
- **https://m6r.site** (after DNS setup)
- **https://m6r-portfolio-xxxxx.run.app** (Cloud Run URL)
- **https://m6r-site.web.app** (Firebase default URL)

## 📊 Check Deployment Status

```powershell
# View Cloud Run service
gcloud run services describe m6r-portfolio --region us-central1

# View logs
gcloud run services logs read m6r-portfolio --region us-central1 --limit 20

# Check Firebase hosting
firebase hosting:channel:list
```

## 🔄 Update Your Site Later

```powershell
# Update backend
gcloud run deploy m6r-portfolio --source . --platform managed --region us-central1

# Update frontend
firebase deploy --only hosting
```

---

**Need help?** See full guide in [FIREBASE_DEPLOYMENT.md](FIREBASE_DEPLOYMENT.md)
