# B2B Outbound Automation Platform

**AI application engineering case study** · Python, FastAPI, SQLite and the OpenAI SDK

The backend helps a sales team answer three questions about a prospect. Why should this lead get attention? What might the company need? What could a first email say? The system uses explicit rules for the first question and separate language model interfaces for the other two. The offline demo uses a fictional prospect and mocked AI responses.

## Business Problem

A sales representative reviewing a list of prospects has to compare company profiles, look for relevant business needs and turn those findings into a first message. A missing website or company size can change how two people prioritize the same lead. A plausible but unsupported claim can also slip from a research note into an email.

The engineering goal was to make the priority decision explainable and give a reviewer a chance to check assumptions before using a draft.

## Solution Overview

FastAPI exposes separate operations for lead management, scoring, company research and email drafting. A caller can score a stored lead without making a model request. The response includes the points awarded for each factor, the priority category, reasons and a recommended action.

The two AI services accept different inputs and return different structured results. This separation lets a caller review a research summary before supplying it to the email service alongside a product description. The backend leaves that handoff to the caller.

## System Architecture

The [system architecture diagram](ARCHITECTURE.md) shows the database and model boundaries. The scoring route retrieves a lead through SQLAlchemy and passes its fields to a Python function. The AI routes work from supplied information and share an OpenAI client factory. The diagram shows the intended external connection. Live connectivity remains unverified.

## Technical Implementation

| Component | Responsibility |
|---|---|
| Python | Implements the scoring weights, priority thresholds and service logic. |
| FastAPI | Validates requests through typed route parameters and exposes separate HTTP operations. |
| SQLAlchemy | Maps lead records to Python objects and provides database sessions to the routes. |
| SQLite | Stores local lead records. Scoring tests use a separate in-memory database. |
| Pydantic | Defines input and output contracts and validates returned JSON, including the research confidence range of 0 to 1. |
| OpenAI SDK | Provides the Chat Completions interface for research and email drafting. Both services request JSON objects. |
| Pytest | Tests scoring, API behavior and service failure handling with synthetic inputs and controlled dependencies. |

## End-to-End Workflow

The [offline demonstration](../demo/README.md) illustrates a sequence of three operations using Northstar AI, a fictional SaaS company. The files are separate examples of the handoff a caller would manage.

1. **Prioritize the lead.** The [scoring result](../demo/01_lead_scoring.json) awards 30 points for industry fit, 25 for company size, 15 for website presence, 15 for contactability, 10 for profile completeness and 5 for a recorded source. The total is **100/100**, above the high-priority threshold of 75. This score measures fit against configured rules. It does not estimate the probability of a sale.
2. **Review a research hypothesis.** The [mock research response](../demo/02_company_research.json) suggests that manual prospect research could be a pain point and that lead qualification could be relevant. The confidence value of 0.85 is fixture data. No external source verified the hypothesis or calibrated that value.
3. **Prepare a message for review.** The [mock email draft](../demo/03_email_generation.json) uses the subject “Improving Your Sales Workflow” and invites the prospect to a short demonstration. The service returns the subject, body and call to action separately. No email was sent.

## Testing & Validation

**All 25 automated tests passed offline**, including **12 AI service tests** and 13 other backend and API tests. The [test report](TEST_REPORT.md) documents the scope. The [service suite](../tests/test_ai_services.py) applies six scenarios to each of the two AI services.

| Scenario | Behavior under test |
|---|---|
| Valid structured response | Parse the expected typed result. |
| Empty response, malformed JSON or missing required fields | Reject unusable output before returning a successful result. |
| Simulated SDK error or timeout | Exercise failure handling without a network request. |

The scoring API tests also check that a missing lead returns HTTP 404 and that scoring leaves the stored lead unchanged. These tests establish contract behavior. They do not measure live model quality, response latency or email deliverability.

## Security & Reliability

The [client factory](../backend/services/ai/client.py) reads `OPENAI_API_KEY` from the environment at runtime and fails if it is absent. The client specifies a **30-second timeout** and **zero automatic SDK retries**. Both AI services cap each completion at **800 tokens**. The cap limits output length, while input volume and request count would still affect cost. Timeout tests use simulated exceptions and measure no elapsed network time.

## Engineering Challenges

- **Structured output validation.** A JSON object can still omit a subject or contain an out-of-range confidence value. Each service parses the response against its own Pydantic model. Factual accuracy still needs separate review.
- **Mocking external dependencies.** API tests replace service functions. Service tests replace the client factory so the real parsing logic runs against controlled responses. An unexpected attempt to create an unmocked client fails the service test.
- **Error handling.** The [AI routes](../backend/api/ai.py) map provider errors and invalid output to HTTP 502 and service configuration failures to HTTP 503. Callers can distinguish an unavailable service from a usable draft.
- **Test isolation.** The [scoring API fixture](../tests/test_scoring_api.py) overrides FastAPI's database dependency, shares an in-memory SQLite connection across the test client and removes the override during teardown. This keeps the application database outside the test path.

## Limitations & Next Steps

Live OpenAI integration, actual email delivery, n8n orchestration and production deployment remain unverified or incomplete. A useful next step is a controlled evaluation of research claims against supplied evidence. Before enabling delivery, the workflow would also need a human approval step, a sandbox mail provider and checks that a repeated request cannot send the same message twice.
