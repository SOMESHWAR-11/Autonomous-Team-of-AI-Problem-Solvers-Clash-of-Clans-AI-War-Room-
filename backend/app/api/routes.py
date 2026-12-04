
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.vision.service import detect_objects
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



@router.post("/vision/detect")
async def detect_image(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required.")

    try:
        image_bytes = await file.read()

        if not image_bytes:
            raise HTTPException(status_code=400, detail="Uploaded image is empty.")

        if len(image_bytes) > 10 * 1024 * 1024:
            raise HTTPException(status_code=413, detail="Image exceeds 10 MB limit.")

        return detect_objects(image_bytes, file.filename)

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

    finally:
        await file.close()
