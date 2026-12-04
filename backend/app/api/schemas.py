
from pydantic import BaseModel, Field
from typing import List, Optional


class HealthResponse(BaseModel):
    status: str
    project: str
    version: str


class ProjectResponse(BaseModel):
    project_name: str
    version: str
    supported_town_halls: List[int]
    development_status: str


class AnalysisRequest(BaseModel):
    enemy_town_hall: int = Field(ge=1, le=5)
    player_town_hall: int = Field(ge=1, le=5)
    army_capacity: int = Field(gt=0)
    troop_levels: dict[str, int]
    available_spells: List[str] = []
    notes: Optional[str] = None


class AnalysisResponse(BaseModel):
    analysis_id: str
    status: str
    message: str
