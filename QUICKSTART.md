# 🚀 Quick Start Guide - Python

## Get Your API Running in 5 Minutes

### Step 1: Get Google Gemini API Key (2 minutes)

1. Go to https://aistudio.google.com
2. Sign in with your Google account
3. Click **"Get API Key"** button
4. Click **"Create API key in new project"**
5. **Copy the API key** - you'll need this!

### Step 2: Setup Locally (1 minute)

```bash
# Navigate to project folder
cd chitkara-qualifier-api

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create environment file
cp .env.example .env
```

### Step 3: Configure (1 minute)

Edit `.env` file:

```env
PORT=3000
OFFICIAL_EMAIL=your.email@chitkara.edu.in    # ← Your Chitkara email
GEMINI_API_KEY=paste_your_key_here            # ← Paste the API key from Step 1
```

### Step 4: Run (30 seconds)

```bash
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:3000
```

### Step 5: Test (30 seconds)

Open a new terminal and run:

```bash
# Test health endpoint
curl http://localhost:3000/health

# Test fibonacci
curl -X POST http://localhost:3000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"fibonacci": 5}'
```

If you see responses with `"is_success": true`, you're good to go! ✅

---

## Deploy to Production (Choose One)

### Option A: Vercel (Recommended)

1. Install Vercel CLI: `pip install vercel`
2. Deploy: `vercel`
3. Add environment variables in dashboard
4. Done!

### Option B: Railway

1. Go to https://railway.app
2. New Project → Deploy from GitHub
3. Add environment variables
4. Done!

### Option C: Render

1. Go to https://render.com
2. New Web Service → Connect GitHub
3. Build: `pip install -r requirements.txt`
4. Start: `gunicorn app:app`
5. Add environment variables
6. Deploy!

---

## Full Test Suite

```bash
python test.py
```

---

## Troubleshooting

**"No module named 'flask'"**
```bash
pip install -r requirements.txt
```

**"GEMINI_API_KEY not found"**
- Check your `.env` file exists
- Verify the API key is pasted correctly

**"Port already in use"**
- Change PORT in `.env` to another number (e.g., 3001)

---

**You're all set! Good luck with the qualifier! 🎯**
