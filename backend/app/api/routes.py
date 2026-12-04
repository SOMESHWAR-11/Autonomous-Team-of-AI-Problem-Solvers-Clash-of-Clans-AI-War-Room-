
from fastapi import APIRouter
from app.config import settings
from app.api.schemas import (
    HealthResponse,
    ProjectResponse,
    AnalysisRequest,
    AnalysisResponse
)

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="healthy",
        project=settings.PROJECT_NAME,
        version=settings.PROJECT_VERSION
    )


@router.get("/project", response_model=ProjectResponse)
def project_info():
    return ProjectResponse(
        project_name=settings.PROJECT_NAME,
        version=settings.PROJECT_VERSION,
        supported_town_halls=[1, 2, 3, 4, 5],
        development_status="Phase 1 - Backend foundation"
    )


@router.post("/analysis/validate", response_model=AnalysisResponse)
def validate_analysis(request: AnalysisRequest):
    return AnalysisResponse(
        analysis_id="test-analysis-001",
        status="received",
        message="Input validation successful. Attack analysis is not implemented yet."
    )
