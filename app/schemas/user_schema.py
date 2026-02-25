from pydantic import BaseModel, EmailStr
from typing import List, Optional
from enum import Enum


class ExperienceLevelEnum(str, Enum):
    beginner = "Beginner"
    intermediate = "Intermediate"
    advanced = "Advanced"


class PreferredRoleEnum(str, Enum):
    frontend = "Frontend"
    backend = "Backend"
    ai_ml = "AI/ML"
    designer = "Designer"
    pitching = "Pitching"


class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class ProfileCreateRequest(BaseModel):
    name: str
    college: str
    bio: Optional[str] = None
    skills: Optional[List[str]] = None
    experience_level: ExperienceLevelEnum
    preferred_role: PreferredRoleEnum
