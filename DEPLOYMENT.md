# 🚀 Deployment Guide - Python Flask API

## Prerequisites

✅ Code pushed to a public GitHub repository  
✅ Google Gemini API key obtained  
✅ Chitkara email address ready  

---

## 📋 Pre-Deployment Checklist

1. **Update Email in Code**
   - Open `.env` file
   - Replace `your.email@chitkara.edu.in` with your actual email

2. **Test Locally**
   ```bash
   pip install -r requirements.txt
   python app.py
   # In another terminal:
   python test.py
   ```

3. **Commit and Push to GitHub**
   ```bash
   git add .
   git commit -m "Ready for deployment"
   git push origin main
   ```

---

## 🌐 Option 1: Vercel (Easiest for Python)

### Step-by-Step:

1. **Install Vercel CLI**
   ```bash
   pip install vercel
   ```

2. **Login to Vercel**
   ```bash
   vercel login
   ```

3. **Deploy**
   ```bash
   vercel
   ```

4. **Set Environment Variables**
   ```bash
   vercel env add OFFICIAL_EMAIL
   # Enter your email when prompted
   
   vercel env add GEMINI_API_KEY
   # Enter your API key when prompted
   ```

5. **Deploy to Production**
   ```bash
   vercel --prod
   ```

6. **Get Your URL**
   - Copy the deployment URL (e.g., `https://your-project.vercel.app`)

### Web Interface Method:

1. Go to https://vercel.com
2. Import your GitHub repository
3. Vercel will auto-detect Python/Flask
4. Add environment variables:
   - `OFFICIAL_EMAIL`
   - `GEMINI_API_KEY`
5. Deploy

---

## 🚂 Option 2: Railway

### Step-by-Step:

1. **Go to Railway**
   - Visit https://railway.app
   - Sign up/Login with GitHub

2. **Create New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Railway Auto-Detects Python**
   - It will automatically detect `requirements.txt`
   - It will use the `Procfile` for start command

4. **Add Environment Variables**
   - Go to "Variables" tab
   - Click "New Variable"
   - Add:
     - `OFFICIAL_EMAIL` = your.email@chitkara.edu.in
     - `GEMINI_API_KEY` = your_gemini_api_key

5. **Deploy**
   - Railway auto-deploys
   - Click "Generate Domain" under Settings
   - Copy the URL

---

## 🎨 Option 3: Render

### Step-by-Step:

1. **Go to Render**
   - Visit https://render.com
   - Sign up/Login with GitHub

2. **Create Web Service**
   - Click "New" → "Web Service"
   - Connect your GitHub account
   - Select your repository

3. **Configure Service**
   - **Name:** `chitkara-qualifier-api`
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** Free

4. **Add Environment Variables**
   - Click "Environment" tab
   - Add:
     - `OFFICIAL_EMAIL` = your.email@chitkara.edu.in
     - `GEMINI_API_KEY` = your_gemini_api_key

5. **Deploy**
   - Click "Create Web Service"
   - Wait 3-5 minutes
   - Copy the URL (e.g., `https://your-project.onrender.com`)

---

## 💜 Option 4: Heroku

### Step-by-Step:

1. **Install Heroku CLI**
   - Download from https://devcenter.heroku.com/articles/heroku-cli

2. **Login**
   ```bash
   heroku login
   ```

3. **Create Heroku App**
   ```bash
   heroku create chitkara-qualifier-api
   ```

4. **Set Environment Variables**
   ```bash
   heroku config:set OFFICIAL_EMAIL=your.email@chitkara.edu.in
   heroku config:set GEMINI_API_KEY=your_gemini_api_key
   ```

5. **Deploy**
   ```bash
   git push heroku main
   ```

6. **Get Your URL**
   ```bash
   heroku open
   ```

---

## ✅ Post-Deployment Verification

After deploying, test all endpoints:

```bash
# Replace YOUR_URL with your deployment URL
export API_URL="https://your-project.vercel.app"

# 1. Health check
curl $API_URL/health

# 2. Fibonacci
curl -X POST $API_URL/bfhl \
  -H "Content-Type: application/json" \
  -d '{"fibonacci": 7}'

# 3. Prime
curl -X POST $API_URL/bfhl \
  -H "Content-Type: application/json" \
  -d '{"prime": [2,4,7,9,11]}'

# 4. LCM
curl -X POST $API_URL/bfhl \
  -H "Content-Type: application/json" \
  -d '{"lcm": [12,18,24]}'

# 5. HCF
curl -X POST $API_URL/bfhl \
  -H "Content-Type: application/json" \
  -d '{"hcf": [24,36,60]}'

# 6. AI (requires API key configured)
curl -X POST $API_URL/bfhl \
  -H "Content-Type: application/json" \
  -d '{"AI": "What is the capital of India?"}'
```

All tests should return `"is_success": true` with correct data.

---

## 🆘 Troubleshooting

### Common Issues:

**1. API returns 500 error**
- Check environment variables are set
- Verify GEMINI_API_KEY is correct
- Check deployment logs

**2. "ModuleNotFoundError"**
- Ensure `requirements.txt` is in repository
- Check build logs for errors
- Verify all dependencies are listed

**3. AI endpoint fails**
- Verify GEMINI_API_KEY is valid
- Check API quota at https://aistudio.google.com
- Test API key locally first

**4. Build fails**
- Check Python version (use 3.8+)
- Verify `Procfile` exists
- Check `requirements.txt` formatting

### Checking Logs:

**Vercel:**
```bash
vercel logs
```

**Railway:**
- Dashboard → Project → Deployments → View Logs

**Render:**
- Dashboard → Service → Logs tab

**Heroku:**
```bash
heroku logs --tail
```

---

## 📝 Important Notes

### Python Version

All platforms support Python 3.8+. If you need to specify:

**Create `runtime.txt`:**
```
python-3.11
```

### Environment Variables

Always set these on your deployment platform:
- `OFFICIAL_EMAIL`
- `GEMINI_API_KEY`

Never commit `.env` file to GitHub!

---

## 🎯 Quick Reference

### Vercel
- **URL Pattern:** `https://project-name.vercel.app`
- **Deployment Time:** 1-2 minutes
- **Free Tier:** Yes
- **Logs:** `vercel logs`

### Railway
- **URL Pattern:** `https://project-name.up.railway.app`
- **Deployment Time:** 2-3 minutes
- **Free Tier:** Limited hours
- **Logs:** Dashboard

### Render
- **URL Pattern:** `https://project-name.onrender.com`
- **Deployment Time:** 3-5 minutes
- **Free Tier:** Yes (sleeps after inactivity)
- **Logs:** Dashboard → Logs tab

### Heroku
- **URL Pattern:** `https://app-name.herokuapp.com`
- **Deployment Time:** 2-4 minutes
- **Free Tier:** No (paid only)
- **Logs:** `heroku logs --tail`

---

**Good luck with your deployment! 🚀**
