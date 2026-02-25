from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project
from app.schemas.project_schema import ProjectCreateRequest, ProjectResponse
from app.services.auth_service import get_current_user
from app.models.user import User

router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_project(
    data: ProjectCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new project. The creator is automatically added as the first member."""

    new_project = Project(
        title=data.title,
        description=data.description,
        hackathon_name=data.hackathon_name,
        category=data.category.value,
        required_skills=[skill.value for skill in data.required_skills],
        team_size=data.team_size,
        current_members=1,
        creator_id=current_user.id
    )

    new_project.members.append(current_user)

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return {
        "message": "Project created successfully",
        "project": {
            "id": new_project.id,
            "title": new_project.title,
            "description": new_project.description,
            "hackathon_name": new_project.hackathon_name,
            "category": new_project.category,
            "required_skills": new_project.required_skills,
            "team_size": new_project.team_size,
            "current_members": new_project.current_members,
            "creator_id": new_project.creator_id,
        }
    }


@router.get("/mine", status_code=status.HTTP_200_OK)
def get_my_projects(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all projects created by or joined by the currently authenticated user."""
    return [
        {
            "id": p.id,
            "title": p.title,
            "description": p.description,
            "hackathon_name": p.hackathon_name,
            "category": p.category,
            "required_skills": p.required_skills,
            "team_size": p.team_size,
            "current_members": p.current_members,
            "is_creator": p.creator_id == current_user.id,
        }
        for p in current_user.projects
    ]


@router.get("/user/{user_id}", status_code=status.HTTP_200_OK)
def get_user_projects(user_id: int, db: Session = Depends(get_db)):
    """Get all projects for any user by their user ID."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return [
        {
            "id": p.id,
            "title": p.title,
            "description": p.description,
            "hackathon_name": p.hackathon_name,
            "category": p.category,
            "required_skills": p.required_skills,
            "team_size": p.team_size,
            "current_members": p.current_members,
            "is_creator": p.creator_id == user_id,
        }
        for p in user.projects
    ]


@router.get("/", status_code=status.HTTP_200_OK)
def list_projects(db: Session = Depends(get_db)):
    """List all projects."""
    projects = db.query(Project).all()
    return [
        {
            "id": p.id,
            "title": p.title,
            "description": p.description,
            "hackathon_name": p.hackathon_name,
            "category": p.category,
            "required_skills": p.required_skills,
            "team_size": p.team_size,
            "current_members": p.current_members,
            "creator_id": p.creator_id,
        }
        for p in projects
    ]


@router.get("/{project_id}", status_code=status.HTTP_200_OK)
def get_project(project_id: int, db: Session = Depends(get_db)):
    """Get a single project by ID."""
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    return {
        "id": project.id,
        "title": project.title,
        "description": project.description,
        "hackathon_name": project.hackathon_name,
        "category": project.category,
        "required_skills": project.required_skills,
        "team_size": project.team_size,
        "current_members": project.current_members,
        "creator_id": project.creator_id,
        "members": [{"id": m.id, "name": m.name, "role": m.role} for m in project.members],
    }