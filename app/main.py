from fastapi import FastAPI
from app.database import engine, Base
from app.models import user, user_profile, project, user_project
from app.routes import auth, project as project_router

app = FastAPI(title="Microland API")

Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(project_router.router)


@app.get("/")
def root():
    return {"message": "Backend is running"}