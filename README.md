# 🛡️ ScamShield — Detect. Protect. Empower.

A real-world impact web application that helps people detect and avoid scams by analyzing messages for fraud signals.

## Architecture

```
scamshield/
├── backend/                      # FastAPI Python Backend
│   ├── app/
│   │   ├── main.py              # App entry point + CORS
│   │   ├── config.py            # Settings & configuration
│   │   ├── models/
│   │   │   └── schemas.py       # Pydantic request/response models
│   │   ├── routers/
│   │   │   └── analysis.py      # API route handlers
│   │   ├── services/
│   │   │   └── scam_detector.py # Core detection engine
│   │   └── utils/
│   │       └── patterns.py      # Scam pattern definitions
│   ├── requirements.txt
│   └── run.py
├── frontend/                     # React + Vite Frontend
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── components/
│   │   │   ├── Header.jsx
│   │   │   ├── Hero.jsx
│   │   │   ├── MessageInput.jsx
│   │   │   ├── ResultsPanel.jsx
│   │   │   ├── ScoreRing.jsx
│   │   │   ├── RedFlags.jsx
│   │   │   ├── ThreatClassification.jsx
│   │   │   ├── SafetyAdvice.jsx
│   │   │   └── Footer.jsx
│   │   ├── hooks/
│   │   │   └── useAnalysis.js
│   │   ├── utils/
│   │   │   └── api.js
│   │   └── styles/
│   │       └── global.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## Quick Start

### Backend
```bash
cd backend
pip install -r requirements.txt
python run.py
# API → http://localhost:8000
# Docs → http://localhost:8000/docs
```

### Frontend
```bash
cd frontend
npm install
npm run dev
# App → http://localhost:5173
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/analyze` | Analyze a message for scam indicators |
| GET | `/api/v1/health` | Health check |
| GET | `/api/v1/examples` | Get example scam messages for testing |
| GET | `/api/v1/stats` | Get cumulative analysis statistics |

## Features
- Scam probability score (0–100%) with animated ring
- Risk classification: Low / Medium / High
- 8 detection categories with weighted scoring
- Scam type classification (Phishing, Lottery, Job, Payment Fraud, etc.)
- Contextual red flag explanations
- Actionable safety advice
- Quick-load example messages for demo

## Future Enhancements
- AI/LLM-powered deep analysis
- URL/link reputation scanning
- Email header analysis
- Image OCR scam detection
- Browser extension
- Multi-language support
