from sqlalchemy.orm import Session

from app.models.risk_assessment import RiskAssessment

from app.utils.risk_engine import calculate_risk_score



def assess_risk(
    data,
    user_id: int,
    db: Session
):

    result = calculate_risk_score(data)


    assessment = RiskAssessment(

        user_id=user_id,

        risk_score=result["risk_score"],

        risk_level=result["risk_level"],

        age=data.age,

        investing_experience=data.investing_experience,

        loss_tolerance=data.loss_tolerance,

        investment_horizon=data.investment_horizon,

        investment_goal=data.investment_goal,

        investment_percentage=data.investment_percentage,

        trading_experience=data.trading_experience
    )


    db.add(assessment)

    db.commit()

    db.refresh(assessment)


    return assessment