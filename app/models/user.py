from sqlalchemy import Column, Integer, String
from app.database import Base
from sqlalchemy.orm import relationship
from app.models.user_project import user_projects


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)

    # 1-to-1 relationship with UserProfile
    profile = relationship("UserProfile", back_populates="user", uselist=False)

    # Many-to-many relationship with Projects
    projects = relationship(
        "Project",
        secondary="user_projects",
        back_populates="members"
    )