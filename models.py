from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base

class GameResult(Base):
    __tablename__ = "game_results"
    id = Column(Integer, primary_key=True, index=True)
    secret_word = Column(String, nullable=False)
    difficulty = Column(String, nullable=False)
    status = Column(String, nullable=False)
    attempts_used = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now())