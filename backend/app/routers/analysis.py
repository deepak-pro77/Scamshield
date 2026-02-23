"""API route handlers for scam analysis."""

from fastapi import APIRouter, HTTPException
from app.models.schemas import (
    AnalysisRequest,
    AnalysisResponse,
    HealthResponse,
    StatsResponse,
    ExampleMessage,
)
from app.services.scam_detector import scam_detector
from app.utils.patterns import EXAMPLE_MESSAGES
from app.config import get_settings

router = APIRouter()

# In-memory stats (use a database in production)
_stats = {"total_scans": 0, "threats_detected": 0, "safe_messages": 0}


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Check if the API is running."""
    settings = get_settings()
    return HealthResponse(
        status="healthy",
        app=settings.APP_NAME,
        version=settings.APP_VERSION,
    )


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_message(request: AnalysisRequest):
    """
    Analyze a message for scam indicators.

    Returns a scam probability score, risk level, detected red flags,
    scam type classification, and safety advice.
    """
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    try:
        result = scam_detector.analyze(request.message)

        # Update stats
        _stats["total_scans"] += 1
        if result.score >= 50:
            _stats["threats_detected"] += 1
        else:
            _stats["safe_messages"] += 1

        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/examples", response_model=list[ExampleMessage])
async def get_examples():
    """Return example messages for testing the analyzer."""
    return [
        ExampleMessage(
            key=key,
            label=data["label"],
            icon=data["icon"],
            message=data["message"],
        )
        for key, data in EXAMPLE_MESSAGES.items()
    ]


@router.get("/stats", response_model=StatsResponse)
async def get_stats():
    """Return cumulative analysis statistics."""
    return StatsResponse(**_stats)
