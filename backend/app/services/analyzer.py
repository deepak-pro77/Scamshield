"""
Core scam analysis engine.

Analyzes text messages against known scam patterns and produces
a risk score, classification, and detailed red flag breakdown.
"""

from app.models.schemas import (
    AnalysisResult,
    RedFlag,
    ScamType,
    PatternScore,
    RiskLevel,
    Severity,
)
from app.utils.patterns import SCAM_PATTERNS, SCAM_TYPES
from app.services.advisor import generate_safety_advice


def analyze_message(text: str) -> AnalysisResult:
    """
    Run the full analysis pipeline on a message.

    Steps:
        1. Pattern matching across all categories
        2. Score calculation with weighted normalization
        3. Scam type classification
        4. Risk level determination
        5. Summary generation
        6. Safety advice generation

    Args:
        text: The suspicious message to analyze.

    Returns:
        AnalysisResult with score, flags, classification, and advice.
    """

    total_score = 0.0
    max_possible = 0.0
    detected_flags: list[RedFlag] = []
    pattern_scores: list[PatternScore] = []

    # ── Step 1: Pattern matching ──

    for key, category in SCAM_PATTERNS.items():
        category_hits = 0
        matched_snippets: list[str] = []

        for pattern in category["patterns"]:
            match = pattern.search(text)
            if match:
                category_hits += 1
                matched_snippets.append(match.group(0))

        weight = category["weight"]
        max_possible += weight

        if category_hits > 0:
            # Score scales with how many patterns matched relative to total
            threshold = max(len(category["patterns"]) * 0.4, 1)
            raw_score = min(weight, weight * (category_hits / threshold))
            total_score += raw_score

            # Determine severity
            ratio = raw_score / weight
            if ratio >= 0.7:
                severity = Severity.HIGH
            elif ratio >= 0.35:
                severity = Severity.MEDIUM
            else:
                severity = Severity.LOW

            detected_flags.append(
                RedFlag(
                    label=category["label"],
                    description=category["description"],
                    severity=severity,
                    matched_snippets=matched_snippets[:3],
                )
            )

            pattern_scores.append(
                PatternScore(
                    category=category["label"],
                    score=round((raw_score / weight) * 100),
                    weight=weight,
                )
            )
        else:
            pattern_scores.append(
                PatternScore(
                    category=category["label"],
                    score=0,
                    weight=weight,
                )
            )

    # ── Step 2: Score normalization ──

    score = round((total_score / max_possible) * 100) if max_possible > 0 else 0

    # Bonus for combined signals (multiple categories = higher danger)
    flag_count = len(detected_flags)
    if flag_count >= 5:
        score = min(99, score + 10)
    elif flag_count >= 3:
        score = min(99, score + 5)

    # Floor enforcement
    if flag_count >= 4 and score < 65:
        score = 65
    elif flag_count >= 2 and score < 40:
        score = 40

    score = max(0, min(99, score))

    # ── Step 3: Scam type classification ──

    scam_type = _classify_scam_type(text, score)

    # ── Step 4: Risk level ──

    if score >= 70:
        risk_level = RiskLevel.HIGH
        risk_color = "high"
    elif score >= 40:
        risk_level = RiskLevel.MEDIUM
        risk_color = "medium"
    else:
        risk_level = RiskLevel.LOW
        risk_color = "low"

    # ── Step 5: Summary ──

    summary = _generate_summary(score, flag_count)

    # ── Step 6: Safety advice ──

    advice = generate_safety_advice(score, detected_flags, scam_type)

    # Sort pattern scores descending
    pattern_scores.sort(key=lambda p: p.score, reverse=True)

    return AnalysisResult(
        score=score,
        risk_level=risk_level,
        risk_color=risk_color,
        summary=summary,
        scam_type=scam_type,
        red_flags=detected_flags,
        pattern_scores=pattern_scores[:6],
        safety_advice=advice,
    )


def _classify_scam_type(text: str, score: int) -> ScamType:
    """Classify the message into a scam category."""

    if score < 20:
        return ScamType(type="Likely Legitimate", icon="✅", confidence=0.9)

    best_match = None
    best_count = 0

    for st in SCAM_TYPES:
        matches = st["keywords"].findall(text)
        if len(matches) > best_count:
            best_count = len(matches)
            best_match = st

    if best_match and best_count > 0:
        confidence = min(1.0, best_count * 0.25)
        return ScamType(
            type=best_match["type"],
            icon=best_match["icon"],
            confidence=round(confidence, 2),
        )

    return ScamType(type="General Suspicious", icon="⚠️", confidence=0.5)


def _generate_summary(score: int, flag_count: int) -> str:
    """Generate a human-readable analysis summary."""

    if score >= 70:
        return (
            f"This message shows {flag_count} major red flags consistent with a known "
            f"scam pattern. Do not interact with this message, click any links, or share "
            f"personal information."
        )
    elif score >= 40:
        return (
            f"This message contains {flag_count} suspicious element"
            f"{'s' if flag_count != 1 else ''}. Exercise caution — verify the sender's "
            f"identity through official channels before taking any action."
        )
    elif score >= 15:
        return (
            "This message has minor concerns but appears mostly legitimate. "
            "Stay vigilant and verify any unusual requests through trusted channels."
        )
    else:
        return (
            "This message appears safe. No significant scam indicators were detected. "
            "Standard caution always applies when communicating online."
        )
