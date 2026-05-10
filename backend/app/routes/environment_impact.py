"""Route definitions for environment impact."""

from fastapi import APIRouter
from ..models.environment_impact import EnvironmentImpact

router = APIRouter()

@router.get("/", response_model=list[EnvironmentImpact])
async def get_impact():
    # Placeholder: return empty list
    return []
