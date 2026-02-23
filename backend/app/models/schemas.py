"""Pydantic models for API request/response schemas."""

from pydantic import BaseModel, Field
from enum import Enum


# ── Enums ──

class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


# ── Request Models ──

class AnalysisRequest(BaseModel):
    """Request body for message analysis."""
    message: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="The suspicious message text to analyze",
        examples=["Congratulations! You've won $1,000,000! Click here to claim now."],
    )


# ── Response Models ──

class RedFlag(BaseModel):
    """A detected scam indicator."""
    label: str = Field(..., description="Name of the red flag category")
    description: str = Field(..., description="Explanation of what this flag means")
    severity: Severity = Field(..., description="Severity level: low, medium, high")
    matched_phrases: list[str] = Field(
        default_factory=list,
        description="Example phrases that triggered this flag",
    )


class ScamTypeResult(BaseModel):
    """Classification of the scam type."""
    type: str = Field(..., description="Identified scam category")
    icon: str = Field(..., description="Emoji icon for the scam type")
    confidence: float = Field(
        ..., ge=0, le=100,
        description="Confidence percentage for this classification",
    )


class PatternScore(BaseModel):
    """Score for an individual detection pattern category."""
    category: str = Field(..., description="Pattern category name")
    score: float = Field(..., ge=0, le=100, description="Detection score 0-100")
    label: str = Field(..., description="Human-readable label")


class SafetyAdviceItem(BaseModel):
    """A single safety recommendation."""
    icon: str
    text: str


class AnalysisResponse(BaseModel):
    """Complete analysis result returned to the client."""
    score: int = Field(..., ge=0, le=100, description="Scam probability score 0-100")
    risk_level: RiskLevel = Field(..., description="Overall risk classification")
    summary: str = Field(..., description="Human-readable summary of findings")
    scam_type: ScamTypeResult = Field(..., description="Classified scam type")
    red_flags: list[RedFlag] = Field(
        default_factory=list,
        description="List of detected red flags",
    )
    pattern_scores: list[PatternScore] = Field(
        default_factory=list,
        description="Breakdown scores per detection category",
    )
    safety_advice: list[SafetyAdviceItem] = Field(
        default_factory=list,
        description="Recommended safety actions",
    )
    message_length: int = Field(..., description="Character count of analyzed message")


class HealthResponse(BaseModel):
    status: str = "healthy"
    app: str = "ScamShield"
    version: str = "1.0.0"


class StatsResponse(BaseModel):
    total_scans: int = 0
    threats_detected: int = 0
    safe_messages: int = 0


class ExampleMessage(BaseModel):
    key: str
    label: str
    icon: str
    message: str
