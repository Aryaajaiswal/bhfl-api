# Chitkara Qualifier 1 API - Python Implementation

REST API implementation for Chitkara University 2026 Qualifier 1 assignment using Python and Flask.

## 🚀 Features

- ✅ POST /bfhl - Mathematical operations and AI queries
- ✅ GET /health - Health check endpoint
- ✅ Robust input validation
- ✅ Comprehensive error handling
- ✅ Security guardrails
- ✅ Google Gemini AI integration
- ✅ Production-ready code

## 📋 API Endpoints

### POST /bfhl

Handles five types of operations:

| Operation | Input Type | Output Type | Description |
|-----------|------------|-------------|-------------|
| `fibonacci` | Integer | Array of integers | Generates Fibonacci series |
| `prime` | Array of integers | Array of integers | Filters prime numbers |
| `lcm` | Array of integers | Integer | Calculates LCM |
| `hcf` | Array of integers | Integer | Calculates HCF/GCD |
| `AI` | String | String | AI-powered single-word answer |

### GET /health

Returns server health status.

## 🛠️ Tech Stack

- **Language:** Python 3.8+
- **Framework:** Flask
- **AI Integration:** Google Gemini API
- **Deployment:** Vercel/Railway/Render compatible

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Gemini API key (free from https://aistudio.google.com)

### Setup Steps

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd chitkara-qualifier-api
```

2. **Create virtual environment (recommended)**
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
```

Edit `.env` file:
```env
PORT=3000
OFFICIAL_EMAIL=your.email@chitkara.edu.in
GEMINI_API_KEY=your_gemini_api_key_here
```

5. **Get Google Gemini API Key**
   - Visit https://aistudio.google.com
   - Sign in with Google account
   - Click "Get API Key"
   - Create API key in project
   - Copy and paste into `.env` file

6. **Run the server**
```bash
# Development mode
python app.py

# Production mode (with gunicorn)
gunicorn app:app
```

Server will run at `http://localhost:3000`

## 📝 API Usage Examples

### Example 1: Fibonacci Series

**Request:**
```bash
curl -X POST http://localhost:3000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"fibonacci": 7}'
```

**Response:**
```json
{
  "is_success": true,
  "official_email": "your.email@chitkara.edu.in",
  "data": [0, 1, 1, 2, 3, 5, 8]
}
```

### Example 2: Prime Numbers

**Request:**
```bash
curl -X POST http://localhost:3000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"prime": [2, 4, 7, 9, 11]}'
```

**Response:**
```json
{
  "is_success": true,
  "official_email": "your.email@chitkara.edu.in",
  "data": [2, 7, 11]
}
```

### Example 3: LCM Calculation

**Request:**
```bash
curl -X POST http://localhost:3000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"lcm": [12, 18, 24]}'
```

**Response:**
```json
{
  "is_success": true,
  "official_email": "your.email@chitkara.edu.in",
  "data": 72
}
```

### Example 4: HCF Calculation

**Request:**
```bash
curl -X POST http://localhost:3000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"hcf": [24, 36, 60]}'
```

**Response:**
```json
{
  "is_success": true,
  "official_email": "your.email@chitkara.edu.in",
  "data": 12
}
```

### Example 5: AI Query

**Request:**
```bash
curl -X POST http://localhost:3000/bfhl \
  -H "Content-Type: application/json" \
  -d '{"AI": "What is the capital city of Maharashtra?"}'
```

**Response:**
```json
{
  "is_success": true,
  "official_email": "your.email@chitkara.edu.in",
  "data": "Mumbai"
}
```

### Example 6: Health Check

**Request:**
```bash
curl http://localhost:3000/health
```

**Response:**
```json
{
  "is_success": true,
  "official_email": "your.email@chitkara.edu.in"
}
```

## 🚀 Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions.

### Quick Deploy Options:

- **Vercel:** `vercel` (Recommended)
- **Railway:** https://railway.app
- **Render:** https://render.com
- **Heroku:** `git push heroku main`

## 🧪 Testing

```bash
python test.py
```

## 📁 Project Structure

```
chitkara-qualifier-api/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── Procfile                  # Deployment configuration
├── vercel.json              # Vercel deployment config
├── .env.example             # Environment template
├── .gitignore               # Git ignore rules
├── test.py                  # Test suite
├── utils/
│   ├── __init__.py
│   ├── math_utils.py        # Mathematical operations
│   └── validation.py        # Input validation
└── services/
    ├── __init__.py
    └── ai_service.py        # AI service integration
```

## 👤 Author

**Your Name**
- Email: aryaa3793.beai23@chitkara.edu.in
- GitHub: @Aryaajaiswaal

---

**Built with ❤️ for Chitkara University Qualifier 1 - 2026**
