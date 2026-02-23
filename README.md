ScamShield — Detect. Protect. Empower.

ScamShield is a real-world security web application that helps users identify and avoid scams by analyzing suspicious messages for fraud signals.

Users can paste emails, WhatsApp texts, job offers, payment notifications, or suspicious messages and instantly receive:

Scam probability score (0–100%)

Risk classification (Low / Medium / High)

Detected red flags with explanations

Actionable safety recommendations

ScamShield is built to make scam detection simple, fast, and understandable for non-technical users.

Why ScamShield Matters

Online scams are increasing globally — especially phishing, fake job offers, lottery fraud, and payment scams.

Many people:

Don’t know what red flags to look for

Panic under urgency tactics

Share sensitive information unknowingly

ScamShield helps users make safer decisions before they click or respond.

Core Features

Probability-based scam scoring system

Risk level classification engine

8 weighted detection categories

Scam type classification (Phishing, Lottery, Job Scam, Payment Fraud, etc.)

Red flag breakdown with human-readable explanations

Contextual safety advice

Example message testing system

Cumulative analysis statistics

Architecture Overview

Backend:

REST API with structured routing

Modular detection engine

Weighted pattern analysis system

Health monitoring and statistics endpoints

Frontend:

Modern responsive UI

Dynamic risk visualization (animated score ring)

Modular component structure

Real-time API integration

Project Structure:

scamshield/
├── backend/
├── frontend/
└── README.md

(Full detailed structure available in repository)

API Endpoints
Method	Endpoint	Description
POST	/api/v1/analyze	Analyze message for scam indicators
GET	/api/v1/health	Health check
GET	/api/v1/examples	Example scam messages
GET	/api/v1/stats	Analysis statistics
Local Setup

Backend:

cd backend
pip install -r requirements.txt
python run.py

Frontend:

cd frontend
npm install
npm run dev
Future Roadmap

AI-powered deep semantic analysis

URL reputation scanning

Email header analysis

OCR for screenshot-based scams

Browser extension integration

Multi-language support

Vision

ScamShield aims to evolve into a global consumer security tool accessible via web, browser extensions, and mobile platforms.
