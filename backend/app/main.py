
from fastapi import FastAPI
from app.config import settings
from app.api.routes import router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description=(
        "Multi-agent AI system for Clash of Clans "
        "enemy base analysis and attack strategy recommendations."
    ),
    debug=settings.DEBUG
)

app.include_router(
    router,
    prefix=settings.API_PREFIX,
    tags=["War Room API"]
)


@app.get("/")
def home():
    return {
        "project": settings.PROJECT_NAME,
        "status": "Backend initialized",
        "documentation": "/docs"
    }
