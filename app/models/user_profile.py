from sqlalchemy import Column, Integer, String, Text, JSON, ForeignKey
from app.database import Base
from sqlalchemy.orm import relationship


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)

    name = Column(String(100), nullable=False)
    college = Column(String(255), nullable=False)
    bio = Column(Text, nullable=True)
    skills = Column(JSON, nullable=True)            # e.g. ["React", "Django"]
    experience_level = Column(String(20), nullable=False)   # Beginner / Intermediate / Advanced
    preferred_role = Column(String(50), nullable=False)     # Frontend, Backend, AI/ML, Designer, Pitching

    # Back reference to User
    user = relationship("User", back_populates="profile")
