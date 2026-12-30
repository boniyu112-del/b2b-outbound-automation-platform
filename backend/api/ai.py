import logging
from fastapi import APIRouter, HTTPException
from openai import OpenAIError

from backend.services.ai.company_research import (
    CompanyResearchInput,
    CompanyResearchResult,
    research_company,
)

from backend.services.ai.email_generator import (
    EmailGenerationInput,
    EmailGenerationResult,
    generate_outbound_email,
)


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1/ai",
    tags=["AI Services"],
)


@router.post(
    "/company-research",
    response_model=CompanyResearchResult,
)
def company_research_api(
    data: CompanyResearchInput,
):
    try:
        return research_company(data)
    except RuntimeError:
        logger.exception("Company research service failed")
        raise HTTPException(
            status_code=503,
            detail="AI company research service is temporarily unavailable.",
        )
    except OpenAIError:
        raise HTTPException(
            status_code=502,
            detail="AI company research service unavailable.",
        )
    except ValueError:
        raise HTTPException(
            status_code=502,
            detail="AI returned invalid research data.",
        )


@router.post(
    "/email-generation",
    response_model=EmailGenerationResult,
)
def email_generation_api(
    data: EmailGenerationInput,
):
    try:
        return generate_outbound_email(data)
    except RuntimeError:
        logger.exception("Email generation service failed")
        raise HTTPException(
            status_code=503,
            detail="AI email generation service is temporarily unavailable.",
        )
    except OpenAIError:
        raise HTTPException(
            status_code=502,
            detail="AI email generation service unavailable.",
        )
    except ValueError:
        raise HTTPException(
            status_code=502,
            detail="AI returned invalid email data.",
        )
