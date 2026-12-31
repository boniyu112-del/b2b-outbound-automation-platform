# B2B AI Outbound Automation Platform

An AI-powered B2B sales automation platform built with Python, FastAPI and OpenAI API integration.

## Project Overview

This project demonstrates an AI-assisted B2B sales workflow, combining lead management, intelligent lead scoring, company research and personalized email generation.

## Core Features

### 1. Lead Management
- Create, retrieve, update and delete leads.
- Manage structured company and contact information.

### 2. Intelligent Lead Scoring
- Evaluate industry alignment and company size.
- Assess profile completeness and contactability.
- Generate numerical scores and qualification categories.
- Provide actionable recommendations.

### 3. AI Company Research
- Analyze company information.
- Identify potential business needs and pain points.
- Evaluate product fit.
- Generate sales recommendations and confidence scores.

### 4. AI Email Generation
- Generate personalized B2B outbound emails.
- Adapt messaging to company information.
- Highlight potential business value.
- Generate clear calls to action.

## System Architecture

```text
Client
  |
FastAPI Application
  |
  +-- Lead Management API
  +-- Lead Scoring API
  +-- AI Services
       +-- Company Research
       +-- Email Generation
       +-- OpenAI API
  |
SQLAlchemy ORM
  |
SQLite Database
```

## Technology Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- OpenAI API
- Pytest

## API Endpoints
- GET /api/v1/health
- POST /api/v1/leads
- GET /api/v1/leads
- POST /api/v1/leads/{lead_id}/score
- POST /api/v1/ai/company-research
- POST /api/v1/ai/email-generation

## Installation

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## Testing

Run: python -m pytest -v

Recorded results: 13 backend tests passed and 5 AI API tests passed.
AI success scenarios use mocked responses. Live API integration requires separate verification.

## Security
- Synthetic development data.
- Environment-based API key configuration.
- Database files excluded from Git.
- No real customer information included.

## Development Status

Core backend APIs, lead scoring, company research and email generation have been implemented. Further integration and deployment work remain in progress.

## Author

Boni

AI Application Engineering | Python | AI Integration | Backend Automation

## System Architecture

See [System Architecture](docs/ARCHITECTURE.md) for the system design, core components and processing flow.

## Offline Test Report

See [Offline AI Testing Report](docs/TEST_REPORT.md) for the 25-test validation results, mocked AI scenarios, and limitations.

## Engineering Case Study

Read the [Engineering Case Study](docs/PROJECT_CASE_STUDY.md) for the business problem, architecture, implementation, validation, and engineering challenges.
