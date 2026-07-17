from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.dependencies.auth import get_current_user

from app.models.user import User

from app.schemas.risk_assessment import (
    RiskAssessmentRequest,
    RiskAssessmentResponse
)

from app.services.risk_assessment_service import assess_risk



router = APIRouter(
    prefix="/risk-assessment",
    tags=["Risk Assessment"]
)



@router.post(
    "",
    response_model=RiskAssessmentResponse
)
def calculate_risk(
    assessment: RiskAssessmentRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return assess_risk(
        assessment,
        current_user.id,
        db
    )