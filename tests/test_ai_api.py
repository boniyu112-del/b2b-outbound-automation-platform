from fastapi.testclient import TestClient

from backend.main import app
from backend.api import ai as ai_api

client = TestClient(app)


def test_company_research_success(monkeypatch):
    def mock_research(data):
        return ai_api.CompanyResearchResult(
            company_summary="Synthetic SaaS company.",
            potential_needs=["Sales automation"],
            potential_pain_points=["Manual lead qualification"],
            product_fit="High",
            recommended_approach="Offer a workflow demo.",
            confidence=0.85,
        )

    monkeypatch.setattr(
        ai_api,
        "research_company",
        mock_research,
    )

    response = client.post(
        "/api/v1/ai/company-research",
        json={
            "company_name": "Northstar AI",
            "contact_name": "Alex Morgan",
            "industry": "SaaS",
            "company_size": "51-200",
        },
    )

    assert response.status_code == 200
    assert response.json()["confidence"] == 0.85


def test_email_generation_success(monkeypatch):
    def mock_generate(data):
        return ai_api.EmailGenerationResult(
            subject="Improving your sales workflow",
            email_body="Hello Alex, here is a potential solution.",
            call_to_action="Would you be available for a demo?",
        )

    monkeypatch.setattr(
        ai_api,
        "generate_outbound_email",
        mock_generate,
    )

    response = client.post(
        "/api/v1/ai/email-generation",
        json={
            "company_name": "Northstar AI",
            "contact_name": "Alex Morgan",
            "company_summary": "Synthetic SaaS company.",
            "potential_needs": ["Sales automation"],
            "product_description": "AI sales automation platform.",
        },
    )

    assert response.status_code == 200
    assert response.json()["subject"]


def test_company_research_service_unavailable(monkeypatch):
    def mock_research(data):
        raise RuntimeError("OPENAI_API_KEY is not configured.")

    monkeypatch.setattr(
        ai_api,
        "research_company",
        mock_research,
    )

    response = client.post(
        "/api/v1/ai/company-research",
        json={
            "company_name": "Northstar AI",
            "contact_name": "Alex Morgan",
        },
    )

    assert response.status_code == 503


def test_email_generation_service_unavailable(monkeypatch):
    def mock_generate(data):
        raise RuntimeError("OPENAI_API_KEY is not configured.")

    monkeypatch.setattr(
        ai_api,
        "generate_outbound_email",
        mock_generate,
    )

    response = client.post(
        "/api/v1/ai/email-generation",
        json={
            "company_name": "Northstar AI",
            "contact_name": "Alex Morgan",
            "company_summary": "Synthetic SaaS company.",
            "potential_needs": ["Sales automation"],
            "product_description": "AI sales automation platform.",
        },
    )

    assert response.status_code == 503


def test_company_research_validation_error():
    response = client.post(
        "/api/v1/ai/company-research",
        json={
            "company_name": "Northstar AI",
        },
    )

    assert response.status_code == 422
