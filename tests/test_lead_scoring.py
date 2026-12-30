from backend.services.lead_scoring import (
    LeadScoringInput,
    score_lead,
)


def test_high_potential_lead():
    lead = LeadScoringInput(
        company_name="Northstar AI Solutions",
        contact_name="Alex Morgan",
        email="alex@northstar.test",
        website="https://northstar.test",
        industry="Artificial Intelligence",
        company_size="51-200",
        source="synthetic_dataset",
    )

    result = score_lead(lead)

    assert result.score == 100
    assert result.category == "high"


def test_medium_potential_lead():
    lead = LeadScoringInput(
        company_name="Example Business",
        contact_name="Jordan Lee",
        email="jordan@example.test",
        website="https://example.test",
        industry="Retail",
        company_size="11-50",
        source="synthetic_dataset",
    )

    result = score_lead(lead)

    assert result.score == 63
    assert result.category == "medium"


def test_low_potential_lead():
    lead = LeadScoringInput(
        company_name="Small Test Business",
        contact_name="Taylor Smith",
        email="taylor@example.test",
    )

    result = score_lead(lead)

    assert result.score == 25
    assert result.category == "low"


def test_score_breakdown_matches_total():
    lead = LeadScoringInput(
        company_name="Northstar AI Solutions",
        contact_name="Alex Morgan",
        email="alex@northstar.test",
        website="https://northstar.test",
        industry="AI",
        company_size="201-500",
        source="synthetic_dataset",
    )

    result = score_lead(lead)

    assert sum(result.score_breakdown.values()) == result.score
    assert 0 <= result.score <= 100
    assert result.reasons
    assert result.recommended_action
