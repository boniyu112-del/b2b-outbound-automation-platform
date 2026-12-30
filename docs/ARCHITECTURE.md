# System Architecture

## 1. High-Level Architecture

```mermaid
flowchart TD
    A["Client"] --> B["FastAPI Application"]
    B --> C["Lead Management API"]
    B --> D["Lead Scoring API"]
    B --> E["AI Services API"]
    C --> F["SQLAlchemy ORM"]
    D --> G["Lead Scoring Service"]
    E --> H["Company Research Service"]
    E --> I["Email Generation Service"]
    H --> J["OpenAI Client"]
    I --> J
    F --> K[("SQLite Database")]
    J --> L["OpenAI API"]
```

## 2. Core Components

| Component | Responsibility |
|---|---|
| FastAPI | HTTP API and request handling |
| Lead Management | Create and manage lead records |
| Lead Scoring | Evaluate lead quality and priorities |
| Company Research | Analyze supplied company information |
| Email Generation | Generate personalized B2B emails |
| OpenAI Client | Manage AI model API communication |
| SQLAlchemy | Database access and ORM |
| SQLite | Persistent application storage |

## 3. Main Processing Flow

1. Client submits company and contact information.
2. FastAPI validates incoming requests.
3. Lead data is processed by the relevant service.
4. AI services generate structured research or email results when requested.
5. Results are returned through validated API responses.

## 4. Security Design

- API credentials are loaded from environment variables.
- Synthetic data is used for development and testing.
- Database files are excluded from Git.
- AI responses are validated using Pydantic models.
- No real customer information is included in the demonstration.

## 5. Current Implementation Scope

This document describes the current backend architecture.
Production deployment, workflow orchestration and live integrations require separate implementation and verification.
