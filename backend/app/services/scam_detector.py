"""
ScamShield Detection Engine.

Core service that analyzes messages for scam indicators using
pattern matching, weighted scoring, and contextual classification.
"""

from app.utils.patterns import SCAM_PATTERNS, SCAM_TYPES
from app.models.schemas import (
    AnalysisResponse,
    RedFlag,
    ScamTypeResult,
    PatternScore,
    SafetyAdviceItem,
    RiskLevel,
    Severity,
)


class ScamDetector:
    """Analyzes messages and produces scam probability scores with explanations."""

    def analyze(self, message: str) -> AnalysisResponse:
        """Run full analysis on a message and return structured results."""
        text = message.strip()

        # Step 1: Pattern matching & scoring
        total_score = 0.0
        max_possible = 0.0
        detected_flags: list[RedFlag] = []
        pattern_scores: list[PatternScore] = []

        for key, category in SCAM_PATTERNS.items():
            hits = 0
            matched_phrases: list[str] = []

            for pattern in category["patterns"]:
                match = pattern.search(text)
                if match:
                    hits += 1
                    matched_phrases.append(match.group(0)[:60])

            weight = category["weight"]
            max_possible += weight

            # Score this category proportionally to how many patterns matched
            threshold = max(len(category["patterns"]) * 0.4, 1)
            cat_score = min(weight, weight * (hits / threshold))

            if hits > 0:
                total_score += cat_score
                ratio = cat_score / weight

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
                        matched_phrases=matched_phrases[:3],
                    )
                )
                pattern_scores.append(
                    PatternScore(
                        category=key,
                        score=round(ratio * 100),
                        label=category["label"],
                    )
                )
            else:
                pattern_scores.append(
                    PatternScore(category=key, score=0, label=category["label"])
                )

        # Step 2: Normalize to 0-100 and apply multipliers
        score = round((total_score / max_possible) * 100) if max_possible > 0 else 0
        flag_count = len(detected_flags)

        if flag_count >= 6:
            score = min(99, score + 15)
        elif flag_count >= 5:
            score = min(99, score + 12)
        elif flag_count >= 4:
            score = min(99, score + 8)
        elif flag_count >= 3:
            score = min(99, score + 5)

        # Minimum floors based on flag count
        if flag_count >= 5 and score < 75:
            score = 75
        elif flag_count >= 4 and score < 65:
            score = 65
        elif flag_count >= 3 and score < 50:
            score = 50
        elif flag_count >= 2 and score < 40:
            score = 40

        # Boost if high-severity flags present in critical categories
        high_severity_count = sum(1 for f in detected_flags if f.severity == Severity.HIGH)
        if high_severity_count >= 3 and score < 75:
            score = 75
        elif high_severity_count >= 2 and score < 65:
            score = 65

        score = max(0, min(99, score))

        # Step 3: Risk level
        if score >= 70:
            risk_level = RiskLevel.HIGH
        elif score >= 40:
            risk_level = RiskLevel.MEDIUM
        else:
            risk_level = RiskLevel.LOW

        # Step 4: Scam type classification
        scam_type = self._classify_scam_type(text, score)

        # Step 5: Generate summary
        summary = self._generate_summary(score, flag_count)

        # Step 6: Safety advice
        safety_advice = self._generate_advice(score, detected_flags, scam_type)

        # Sort pattern scores descending
        pattern_scores.sort(key=lambda p: p.score, reverse=True)

        return AnalysisResponse(
            score=score,
            risk_level=risk_level,
            summary=summary,
            scam_type=scam_type,
            red_flags=detected_flags,
            pattern_scores=pattern_scores[:6],
            safety_advice=safety_advice,
            message_length=len(text),
        )

    def _classify_scam_type(self, text: str, score: int) -> ScamTypeResult:
        """Identify the most likely scam category."""
        if score < 20:
            return ScamTypeResult(type="Likely Legitimate", icon="✅", confidence=100 - score)

        best_match = None
        best_count = 0

        for stype in SCAM_TYPES:
            matches = stype["pattern"].findall(text)
            if len(matches) > best_count:
                best_count = len(matches)
                best_match = stype

        if best_match:
            confidence = min(95, 40 + best_count * 12)
            return ScamTypeResult(
                type=best_match["type"],
                icon=best_match["icon"],
                confidence=confidence,
            )

        return ScamTypeResult(type="General Suspicious", icon="⚠️", confidence=50)

    def _generate_summary(self, score: int, flag_count: int) -> str:
        """Create a human-readable summary of findings."""
        if score >= 70:
            return (
                f"This message shows {flag_count} major red flags consistent with a known scam pattern. "
                f"Do not interact with this message, click any links, or share personal information."
            )
        elif score >= 40:
            return (
                f"This message contains {flag_count} suspicious element{'s' if flag_count != 1 else ''}. "
                f"Exercise caution — verify the sender's identity through official channels before taking any action."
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

    def _generate_advice(
        self,
        score: int,
        flags: list[RedFlag],
        scam_type: ScamTypeResult,
    ) -> list[SafetyAdviceItem]:
        """Generate contextual safety recommendations."""
        advice: list[SafetyAdviceItem] = []
        flag_labels = {f.label for f in flags}

        if score >= 70:
            advice.append(SafetyAdviceItem(
                icon="🚫",
                text="Do NOT click any links in this message — they may lead to malicious websites designed to steal your information.",
            ))
            advice.append(SafetyAdviceItem(
                icon="🗑️",
                text="Delete this message immediately and block the sender to prevent further contact.",
            ))
            advice.append(SafetyAdviceItem(
                icon="📢",
                text="Report this as spam/phishing to your email provider or messaging platform.",
            ))

        if score >= 40:
            advice.append(SafetyAdviceItem(
                icon="🔍",
                text="Verify the sender by contacting the organization directly through their official website — never use contact info from the message itself.",
            ))

        if "Requests Personal Info" in flag_labels:
            advice.append(SafetyAdviceItem(
                icon="🔒",
                text="Never share passwords, SSN, credit card numbers, or bank details via email, text, or unfamiliar websites.",
            ))

        if "Money / Prize Claims" in flag_labels or "Too Good To Be True" in flag_labels:
            advice.append(SafetyAdviceItem(
                icon="💡",
                text="Legitimate organizations never ask you to pay fees to receive a prize. If you didn't enter a contest, you didn't win one.",
            ))

        if scam_type.type == "Job Scam":
            advice.append(SafetyAdviceItem(
                icon="💼",
                text="Research the company independently. Legitimate employers never ask for payment or sensitive personal data before hiring.",
            ))

        if score >= 20:
            advice.append(SafetyAdviceItem(
                icon="📋",
                text="If you've already shared personal info, change your passwords immediately and monitor your accounts for suspicious activity.",
            ))

        if score < 20:
            advice.append(SafetyAdviceItem(
                icon="✅",
                text="This message looks legitimate, but always be cautious about unexpected requests or links.",
            ))
            advice.append(SafetyAdviceItem(
                icon="🧠",
                text="General tip: If something feels off, trust your instincts and verify before acting.",
            ))

        return advice


# Singleton instance
scam_detector = ScamDetector()
