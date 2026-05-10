"""Main entry point for the backend application."""

from fastapi import FastAPI
from .routes import project, environment_impact

app = FastAPI(title="EcoConstruct Backend")

app.include_router(project.router, prefix="/projects", tags=["projects"])
app.include_router(environment_impact.router, prefix="/environment", tags=["environment"])

@app.get("/")
async def root():
    return {"message": "Welcome to EcoConstruct API"}
