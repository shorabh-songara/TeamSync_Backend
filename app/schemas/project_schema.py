from pydantic import BaseModel, Field
from typing import List
from enum import Enum


class CategoryEnum(str, Enum):
    ai_ml = "AI/ML"
    fintech = "Fintech"
    web = "Web"
    android = "Android"
    blockchain = "Blockchain"


class SkillEnum(str, Enum):
    react = "React"
    django = "Django"
    kotlin = "Kotlin"
    ml = "ML"
    ui_ux = "UI/UX"
    pitching = "Pitching"


class ProjectCreateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=100, description="Project title")
    description: str = Field(..., min_length=10, description="Project description")
    hackathon_name: str = Field(..., min_length=2, description="Name of the hackathon")
    category: CategoryEnum = Field(..., description="Project category")
    required_skills: List[SkillEnum] = Field(..., min_items=1, description="Required skills for the project")
    team_size: int = Field(..., ge=2, le=10, description="Maximum team size (2–10)")


class ProjectResponse(BaseModel):
    id: int
    title: str
    description: str
    hackathon_name: str
    category: str
    required_skills: List[str]
    team_size: int
    current_members: int
    creator_id: int

    class Config:
        from_attributes = True