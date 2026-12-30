from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.connection import get_db
from backend.database.models import Lead
from backend.services.lead_scoring import (
    LeadScoringInput,
    LeadScoringResult,
    score_lead,
)

router = APIRouter(
    prefix="/api/v1/leads",
    tags=["Lead Scoring"],
)


@router.post("/{lead_id}/score", response_model=LeadScoringResult)
def score_existing_lead(
    lead_id: int,
    db: Session = Depends(get_db),
):
    lead = db.get(Lead, lead_id)

    if lead is None:
        raise HTTPException(
            status_code=404,
            detail="Lead not found",
        )

    scoring_input = LeadScoringInput(
        company_name=lead.company_name,
        contact_name=lead.contact_name,
        email=lead.email,
        website=lead.website,
        industry=lead.industry,
        company_size=lead.company_size,
        source=lead.source,
    )

    return score_lead(scoring_input)
