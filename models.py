from sqlalchemy import Column, Integer, String, DateTime, func, Boolean, ForeignKey
from database import Base

class GameResult(Base):
    __tablename__ = "game_results"
    id = Column(Integer, primary_key=True, index=True)
    secret_word = Column(String, nullable=False)
    difficulty = Column(String, nullable=False)
    status = Column(String, nullable=False)
    attempts_used = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=func.now())
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())