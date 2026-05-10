"""Environment impact data model."""

from pydantic import BaseModel

class EnvironmentImpact(BaseModel):
    month: str
    co2: float
    energy: float
