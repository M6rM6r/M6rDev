# 🌐 Connect Your Custom Domain: www.M6r.dev

Follow these steps to link your new domain `www.M6r.dev` to your Firebase-hosted project.

---

## 1️⃣ Add Domain in Firebase Console
1. Go to the [Firebase Console](https://console.firebase.google.com/).
2. Select your project (**m6r-site**).
3. In the left sidebar, click **Build** > **Hosting**.
4. Scroll down to the **Custom domains** section and click **Add custom domain**.
5. Enter your new domain: `www.M6r.dev`.
6. (Optional) Check the box to "Redirect m6r.dev to www.m6r.dev" if you want both to work.
7. Click **Continue**.

---

## 2️⃣ Verify Domain Ownership
Firebase will provide you with a **TXT record** to add to your domain registrar (e.g., Namecheap, GoDaddy, Google Domains).
1. Copy the **Host** and **Value** provided by Firebase.
2. Log in to your domain registrar's control panel.
3. Find the **DNS Management** section for `M6r.dev`.
4. Add a new **TXT record** with the values from Firebase.
5. Wait a few minutes and click **Verify** in the Firebase Console.

---

## 3️⃣ Add A Records (Final Step)
Once verified, Firebase will give you two **A records** (IP addresses).
1. In your domain registrar's DNS settings, add two **A records**:
   - **Host/Name**: `www` (or `@` for the root domain)
   - **Value/Points to**: The IP addresses provided by Firebase (e.g., `199.36.158.100`).
2. Save your changes.

---

## ⏳ What Happens Next?
- **Propagation**: DNS changes can take anywhere from a few minutes to 24 hours to spread across the internet.
- **SSL Certificate**: Firebase will automatically provision an SSL certificate (HTTPS) for your new domain. This usually takes 1-2 hours after DNS is set up.

---

## 🛠️ Update Project Code
I have prepared a script to update all references of `m6r.site` to `M6r.dev` in your codebase. Run it after your domain is live!

```bash
# Example update command (manual or via script)
python update_domain.py
```

**Status**: 🟠 **AWAITING DNS SETUP**
