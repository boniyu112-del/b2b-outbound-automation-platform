from pydantic import BaseModel, Field


class LeadScoringInput(BaseModel):
    company_name: str
    contact_name: str
    email: str
    website: str | None = None
    industry: str | None = None
    company_size: str | None = None
    source: str | None = None


class LeadScoringResult(BaseModel):
    score: int = Field(ge=0, le=100)
    category: str
    score_breakdown: dict[str, int]
    reasons: list[str]
    recommended_action: str


TARGET_INDUSTRIES = {
    "artificial intelligence",
    "ai",
    "saas",
    "software",
    "technology",
    "information technology",
    "cloud computing",
}


SIZE_SCORES = {
    "1-10": 8,
    "11-50": 18,
    "51-200": 25,
    "201-500": 25,
    "501-1000": 18,
    "1001+": 12,
}


def score_lead(lead: LeadScoringInput) -> LeadScoringResult:
    breakdown = {}
    reasons = []

    industry = (lead.industry or "").strip().lower()

    if industry in TARGET_INDUSTRIES:
        breakdown["industry_fit"] = 30
        reasons.append("Industry matches the demo target industries.")
    else:
        breakdown["industry_fit"] = 0
        reasons.append("Industry is not in the configured target list.")

    size = (lead.company_size or "").strip()
    breakdown["company_size_fit"] = SIZE_SCORES.get(size, 0)

    if breakdown["company_size_fit"] == 25:
        reasons.append("Company size matches the preferred target range.")
    else:
        reasons.append("Company size has partial or no target-profile match.")

    breakdown["website_presence"] = 15 if lead.website else 0
    if lead.website:
        reasons.append("Company website information is available.")

    email = lead.email.strip()
    breakdown["contactability"] = (
        15 if email and "@" in email else 0
    )

    if breakdown["contactability"]:
        reasons.append("Contact email is available.")

    name_complete = bool(
        lead.company_name.strip() and lead.contact_name.strip()
    )
    breakdown["profile_completeness"] = 10 if name_complete else 0

    if name_complete:
        reasons.append("Company and contact names are available.")

    breakdown["source_information"] = 5 if lead.source else 0

    if lead.source:
        reasons.append("Lead acquisition source is recorded.")

    score = min(sum(breakdown.values()), 100)

    if score >= 75:
        category = "high"
        action = "Prioritize for human review and personalized outreach."
    elif score >= 50:
        category = "medium"
        action = "Review missing information before outreach."
    else:
        category = "low"
        action = "Enrich company information before prioritizing."

    return LeadScoringResult(
        score=score,
        category=category,
        score_breakdown=breakdown,
        reasons=reasons,
        recommended_action=action,
    )
