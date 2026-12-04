
from fastapi import FastAPI

app = FastAPI(
    title="Clash of Clans AI War Room",
    description="Multi-agent AI system for enemy base analysis and attack strategy recommendations.",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "project": "Clash of Clans AI War Room",
        "status": "Backend initialized",
        "supported_town_halls": [1, 2, 3, 4, 5]
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
