from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class RiskAssessment(Base):
    __tablename__ = "risk_assessments"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    risk_score = Column(
        Integer,
        nullable=False
    )

    risk_level = Column(
        String,
        nullable=False
    )

    age = Column(
        Integer,
        nullable=False
    )

    investing_experience = Column(
        String,
        nullable=False
    )

    loss_tolerance = Column(
        String,
        nullable=False
    )

    investment_horizon = Column(
        String,
        nullable=False
    )

    investment_goal = Column(
        String,
        nullable=False
    )

    investment_percentage = Column(
        String,
        nullable=False
    )

    trading_experience = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )