from pydantic import BaseModel

from backend.services.ai.client import (
    create_openai_client,
    get_openai_model,
)


class EmailGenerationInput(BaseModel):
    company_name: str
    contact_name: str
    company_summary: str
    potential_needs: list[str]
    product_description: str


class EmailGenerationResult(BaseModel):
    subject: str
    email_body: str
    call_to_action: str


def generate_outbound_email(
    data: EmailGenerationInput,
) -> EmailGenerationResult:

    client = create_openai_client()

    prompt = f"""
Create a personalized B2B outbound email.

Company: {data.company_name}
Contact: {data.contact_name}
Company Summary: {data.company_summary}
Potential Needs: {data.potential_needs}
Product: {data.product_description}

Requirements:
- Write professional natural English.
- Personalize the opening.
- Explain relevant business value.
- Avoid fabricated facts.
- Use a concise call to action.
- Do not claim prior relationships.
- Return JSON with subject, email_body, call_to_action.
"""

    response = client.chat.completions.create(
        model=get_openai_model(),
        messages=[
            {
                "role": "system",
                "content": "You are an expert B2B sales copywriter."
            },
            {
                "role": "user",
                "content": prompt
            },
        ],
        response_format={"type": "json_object"},
        max_completion_tokens=800,
        temperature=0.4,
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("AI returned an empty response.")

    return EmailGenerationResult.model_validate_json(content)
