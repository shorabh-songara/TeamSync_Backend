from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.models.user_profile import UserProfile
from app.schemas.user_schema import RegisterRequest, LoginRequest, ProfileCreateRequest
from app.services.auth_service import hash_password, verify_password, create_access_token, get_current_user

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    """Register a new user. Creates a row in the `users` table only."""

    existing_user = db.query(User).filter(User.email == data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    new_user = User(
        name=data.name,
        email=data.email,
        password=hash_password(data.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    access_token = create_access_token(data={"sub": str(new_user.id)})

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email,
        }
    }


@router.post("/login", status_code=status.HTTP_200_OK)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    """Authenticate a user and return a JWT access token."""

    user = db.query(User).filter(User.email == data.email).first()

    if not user or not verify_password(data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": str(user.id)})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/profile", status_code=status.HTTP_201_CREATED)
def create_profile(
    data: ProfileCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a profile for the authenticated user in the `user_profiles` table."""

    # Check if profile already exists
    existing_profile = db.query(UserProfile).filter(
        UserProfile.user_id == current_user.id
    ).first()

    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Profile already exists. Use PUT /auth/profile to update it."
        )

    profile = UserProfile(
        user_id=current_user.id,
        name=data.name,
        college=data.college,
        bio=data.bio,
        skills=data.skills,
        experience_level=data.experience_level.value,
        preferred_role=data.preferred_role.value,
    )

    db.add(profile)
    db.commit()
    db.refresh(profile)

    return {
        "message": "Profile created successfully",
        "profile": {
            "user_id": profile.user_id,
            "name": profile.name,
            "college": profile.college,
            "bio": profile.bio,
            "skills": profile.skills,
            "experience_level": profile.experience_level,
            "preferred_role": profile.preferred_role,
        }
    }


@router.get("/me", status_code=status.HTTP_200_OK)
def get_me(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Return the authenticated user with their profile."""

    profile = db.query(UserProfile).filter(
        UserProfile.user_id == current_user.id
    ).first()

    return {
        "id": current_user.id,
        "email": current_user.email,
        "profile": {
            "name": profile.name if profile else None,
            "college": profile.college if profile else None,
            "bio": profile.bio if profile else None,
            "skills": profile.skills if profile else None,
            "experience_level": profile.experience_level if profile else None,
            "preferred_role": profile.preferred_role if profile else None,
        }
    }