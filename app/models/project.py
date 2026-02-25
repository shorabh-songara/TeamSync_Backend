from sqlalchemy import Column, Integer, String, Text, ForeignKey, JSON
from app.database import Base
from sqlalchemy.orm import relationship
from app.models.user_project import user_projects


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)

    hackathon_name = Column(String(200), nullable=False)
    category = Column(String(50), nullable=False)       # AI/ML, Fintech, Web, Android, Blockchain

    required_skills = Column(JSON, nullable=True)       # List of skill strings

    team_size = Column(Integer, nullable=False)         # Max team size
    current_members = Column(Integer, default=1)

    creator_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    members = relationship(
        "User",
        secondary="user_projects",
        back_populates="projects"
    )