from sqlalchemy import Column, Integer, String, ForeignKey, DateTime , Text
from sqlalchemy.sql import func

from app.core.database import Base


class AIRecommendation(Base):

    __tablename__ = "ai_recommendations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    recommendation = Column(
        Text,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )