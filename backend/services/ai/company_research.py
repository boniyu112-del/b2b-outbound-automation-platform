from pydantic import BaseModel, Field

from backend.services.ai.client import (
    create_openai_client,
    get_openai_model,
)


class CompanyResearchInput(BaseModel):
    company_name: str
    contact_name: str
    industry: str | None = None
    company_size: str | None = None
    website: str | None = None


class CompanyResearchResult(BaseModel):
    company_summary: str
    potential_needs: list[str]
    potential_pain_points: list[str]
    product_fit: str
    recommended_approach: str
    confidence: float = Field(ge=0, le=1)


def research_company(
    lead: CompanyResearchInput,
) -> CompanyResearchResult:

    client = create_openai_client()

    prompt = f"""
Analyze this B2B prospect using only the supplied information.

Company: {lead.company_name}
Contact: {lead.contact_name}
Industry: {lead.industry or "Unknown"}
Company Size: {lead.company_size or "Unknown"}
Website: {lead.website or "Not provided"}

Do not invent verified company facts.
Clearly distinguish assumptions from known information.

Return:
1. Company summary
2. Potential business needs
3. Potential pain points
4. Product fit
5. Recommended sales approach
6. Confidence score between 0 and 1.
"""

    response = client.chat.completions.create(
        model=get_openai_model(),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a B2B sales research analyst. "
                    "Return accurate, evidence-aware JSON."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        response_format={"type": "json_object"},
        max_completion_tokens=800,
        temperature=0.2,
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("AI returned an empty response.")

    return CompanyResearchResult.model_validate_json(content)
