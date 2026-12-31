import json
from types import SimpleNamespace

import pytest

from backend.services.ai import company_research
from backend.services.ai import email_generator


def make_client(content=None, error=None):
    def create(**kwargs):
        if error is not None:
            raise error
        return SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content=content)
                )
            ]
        )

    return SimpleNamespace(
        chat=SimpleNamespace(
            completions=SimpleNamespace(create=create)
        )
    )


@pytest.fixture(params=[
    (
        company_research,
        company_research.research_company,
        company_research.CompanyResearchInput(
            company_name="Northstar AI",
            contact_name="Alex Morgan",
            industry="SaaS",
        ),
        {
            "company_summary": "Synthetic SaaS company",
            "potential_needs": ["Automation"],
            "potential_pain_points": ["Manual tasks"],
            "product_fit": "High",
            "recommended_approach": "Offer a demo",
            "confidence": 0.85,
        },
    ),
    (
        email_generator,
        email_generator.generate_outbound_email,
        email_generator.EmailGenerationInput(
            company_name="Northstar AI",
            contact_name="Alex Morgan",
            company_summary="Synthetic SaaS company",
            potential_needs=["Automation"],
            product_description="AI automation platform",
        ),
        {
            "subject": "Improve Sales Operations",
            "email_body": "Hello Alex, here is an idea.",
            "call_to_action": "Schedule a demo",
        },
    ),
], ids=["company_research", "email_generation"])
def scenario(request, monkeypatch):
    module, function, payload, valid_result = request.param

    # Fail closed if the service tries to create an unmocked client.
    monkeypatch.setattr(
        module,
        "create_openai_client",
        lambda: (_ for _ in ()).throw(
            AssertionError("Unmocked OpenAI client access")
        ),
    )

    return module, function, payload, valid_result


def test_success(scenario, monkeypatch):
    module, function, payload, valid_result = scenario
    monkeypatch.setattr(
        module, "create_openai_client",
        lambda: make_client(json.dumps(valid_result))
    )

    result = function(payload)
    for key, value in valid_result.items():
        assert getattr(result, key) == value


def test_empty_response(scenario, monkeypatch):
    module, function, payload, _ = scenario
    monkeypatch.setattr(
        module, "create_openai_client",
        lambda: make_client("")
    )

    with pytest.raises(ValueError, match="empty response"):
        function(payload)


def test_invalid_json(scenario, monkeypatch):
    module, function, payload, _ = scenario
    monkeypatch.setattr(
        module, "create_openai_client",
        lambda: make_client("{not valid json")
    )

    with pytest.raises(ValueError):
        function(payload)


def test_missing_required_fields(scenario, monkeypatch):
    module, function, payload, _ = scenario
    monkeypatch.setattr(
        module, "create_openai_client",
        lambda: make_client("{}")
    )

    with pytest.raises(ValueError):
        function(payload)


def test_api_error(scenario, monkeypatch):
    module, function, payload, _ = scenario
    monkeypatch.setattr(
        module, "create_openai_client",
        lambda: make_client(error=RuntimeError("Mock API failure"))
    )

    with pytest.raises(RuntimeError, match="Mock API failure"):
        function(payload)


def test_api_timeout(scenario, monkeypatch):
    from openai import APITimeoutError

    module, function, payload, _ = scenario

    monkeypatch.setattr(
        module,
        "create_openai_client",
        lambda: make_client(
            error=APITimeoutError(request=None)
        ),
    )

    with pytest.raises(APITimeoutError):
        function(payload)
