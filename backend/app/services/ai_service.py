from sqlalchemy.orm import Session

from app.models.risk_assessment import RiskAssessment
from app.models.portfolio import PortfolioAsset
from app.models.ai_recommendation import AIRecommendation

from app.utils.groq_client import generate_with_groq



def generate_recommendation(
    user_id: int,
    db: Session
):

    existing = db.query(AIRecommendation).filter(
        AIRecommendation.user_id == user_id
    ).order_by(
        AIRecommendation.created_at.desc()
    ).first()


    if existing:
        return existing


    risk = db.query(RiskAssessment).filter(
        RiskAssessment.user_id == user_id
    ).order_by(
        RiskAssessment.created_at.desc()
    ).first()


    portfolio = db.query(PortfolioAsset).filter(
        PortfolioAsset.user_id == user_id
    ).all()


    if risk is None:
        return {
            "recommendation": "Please complete risk assessment first."
        }


    portfolio_data = []


    for asset in portfolio:

        portfolio_data.append(
            {
                "name": asset.asset_name,
                "type": asset.asset_type,
                "quantity": asset.quantity,
                "buy_price": asset.buy_price,
                "current_price": asset.current_price
            }
        )


    prompt = f"""
    You are a financial portfolio assistant.

    Analyze this investor:

    Risk Score:
    {risk.risk_score}

    Risk Level:
    {risk.risk_level}

    Investment Goal:
    {risk.investment_goal}


    Portfolio:

    {portfolio_data}


    Provide:

    1. Portfolio analysis
    2. Risk explanation
    3. Suggestions for improvement

    Give practical and easy-to-understand advice.
    """


    recommendation = generate_with_groq(prompt)


    ai_record = AIRecommendation(
        user_id=user_id,
        recommendation=recommendation
    )


    db.add(ai_record)

    db.commit()

    db.refresh(ai_record)


    return ai_record

def regenerate_recommendation(
    user_id: int,
    db: Session
):

    risk = db.query(RiskAssessment).filter(
        RiskAssessment.user_id == user_id
    ).order_by(
        RiskAssessment.created_at.desc()
    ).first()


    portfolio = db.query(PortfolioAsset).filter(
        PortfolioAsset.user_id == user_id
    ).all()


    if risk is None:
        return None


    portfolio_data = []


    for asset in portfolio:

        portfolio_data.append(
            {
                "name": asset.asset_name,
                "type": asset.asset_type,
                "quantity": asset.quantity,
                "buy_price": asset.buy_price,
                "current_price": asset.current_price
            }
        )


    prompt = f"""
    You are a financial portfolio assistant.

    Analyze this investor:

    Risk Score:
    {risk.risk_score}

    Risk Level:
    {risk.risk_level}

    Investment Goal:
    {risk.investment_goal}

    Portfolio:
    {portfolio_data}


    Provide:

    1. Current portfolio analysis
    2. Risk explanation
    3. Suggestions for improvement

    Give practical advice.
    """


    recommendation = generate_with_groq(prompt)


    ai_record = AIRecommendation(
        user_id=user_id,
        recommendation=recommendation
    )


    db.add(ai_record)

    db.commit()

    db.refresh(ai_record)


    return ai_record

def get_ai_history(
    user_id: int,
    db: Session
):

    recommendations = db.query(
        AIRecommendation
    ).filter(
        AIRecommendation.user_id == user_id
    ).order_by(
        AIRecommendation.created_at.desc()
    ).all()


    return recommendations