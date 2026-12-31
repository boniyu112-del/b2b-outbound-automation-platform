# B2B AI Outbound Automation Platform

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![OpenAI SDK](https://img.shields.io/badge/OpenAI%20SDK-202123)
![Pytest](https://img.shields.io/badge/Pytest-0A6EBD?logo=pytest&logoColor=white)

A Python and FastAPI backend that helps sales teams prioritize B2B leads, understand each score, and prepare a personalized outreach draft for human review.

[Project Case Study](docs/PROJECT_CASE_STUDY.md) · [Architecture](docs/ARCHITECTURE.md) · [Test Report](docs/TEST_REPORT.md) · [Offline Demo](demo/README.md)

**Lead Management → Rule-based Scoring → Mocked AI Research → Mocked Email Generation**

**25/25 automated tests passed**, including 12 offline AI service tests.

The demo uses synthetic leads and mocked OpenAI responses. Live OpenAI API validation, production deployment, and real email delivery remain incomplete.

## Key Engineering Highlights

- **Backend APIs.** [FastAPI routes](backend/api/) separate lead management, scoring, and AI services. SQLAlchemy manages lead records in SQLite.
- **Deterministic scoring.** [Python rules](backend/services/lead_scoring.py) explain each score with six weighted factors, a priority category, and a recommended action. Scoring requires no LLM call.
- **LLM integration.** Separate [research](backend/services/ai/company_research.py) and [email drafting](backend/services/ai/email_generator.py) services share an [OpenAI SDK client factory](backend/services/ai/client.py) configured with a 30-second timeout and zero automatic retries.
- **Pydantic validation.** Each service validates the returned JSON against its own schema. Missing fields, malformed JSON, and out-of-range research confidence values are rejected.
- **Automated testing.** [Pytest service tests](tests/test_ai_services.py) simulate provider errors and timeouts. [Scoring API tests](tests/test_scoring_api.py) use in-memory SQLite to verify that scoring leaves lead records unchanged.

## Workflow Walkthrough

Follow Northstar AI, a fictional SaaS prospect, through the demo.

| Step | What the reviewer sees |
| --- | --- |
| 1. [Lead management](backend/api/leads.py) | Create, retrieve, update, or delete a lead with structured company and contact information. |
| 2. [Rule-based scoring](demo/01_lead_scoring.json) | The lead earns 100/100 for industry fit, company size, website presence, contactability, profile completeness, and acquisition source. The rules recommend human review. |
| 3. [Mocked AI research](demo/02_company_research.json) | The sample response identifies manual prospect research as a possible pain point and suggests a product demo. These hypotheses have not been independently verified. |
| 4. [Mocked email generation](demo/03_email_generation.json) | The draft addresses the prospect by name, connects lead qualification to the proposed product, and asks for a short demo. No email is sent. |

## System Architecture

See the [architecture diagram](docs/ARCHITECTURE.md) for component responsibilities and request flow.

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
       +-- OpenAI SDK (mocked in the demo)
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
- OpenAI SDK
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

Open the [local API documentation](http://127.0.0.1:8000/docs) after starting the server.

## Testing

Run the offline suite from the repository root.

```powershell
python -m pytest -v
```

| Test suite | Passed |
| --- | ---: |
| Backend and API tests, including AI routes | 13 |
| Independent offline AI service tests | 12 |
| **Total** | **25** |

The [test report](docs/TEST_REPORT.md) covers mocked responses and simulated failures. These tests do not measure live model quality or network latency.

## Security

- Synthetic development data.
- Environment-based API key configuration.
- Database files excluded from Git.
- No real customer information included.

## Development Status

Core backend APIs, lead scoring, company research and email generation have been implemented. The [engineering case study](docs/PROJECT_CASE_STUDY.md) describes the implementation, validation, and remaining integration work.

## Author

Boni

AI Application Engineering | Python | AI Integration | Backend Automation
