"""Route definitions for projects."""

from fastapi import APIRouter
from ..models.project import Project

router = APIRouter()

@router.get("/", response_model=list[Project])
async def list_projects():
    # Placeholder: return empty list
    return []
