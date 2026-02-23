"""
Safety advice generator.

Produces context-aware safety recommendations based on
the analysis results — tailored to the specific scam type
and red flags detected.
"""

from app.models.schemas import RedFlag, SafetyAdvice, ScamType


def generate_safety_advice(
    score: int,
    flags: list[RedFlag],
    scam_type: ScamType,
) -> list[SafetyAdvice]:
    """
    Generate safety recommendations based on analysis results.

    Args:
        score: The scam probability score (0-100).
        flags: List of detected red flags.
        scam_type: The classified scam type.

    Returns:
        List of SafetyAdvice items.
    """
    advice: list[SafetyAdvice] = []
    flag_labels = {f.label for f in flags}

    # ── High-risk advice ──

    if score >= 70:
        advice.append(SafetyAdvice(
            icon="🚫",
            text=(
                "Do NOT click any links in this message — they may lead to "
                "malicious websites designed to steal your information."
            ),
        ))
        advice.append(SafetyAdvice(
            icon="🗑️",
            text="Delete this message immediately and block the sender to prevent further contact.",
        ))
        advice.append(SafetyAdvice(
            icon="📢",
            text="Report this as spam/phishing to your email provider or messaging platform.",
        ))

    # ── Medium-risk advice ──

    if 40 <= score < 70:
        advice.append(SafetyAdvice(
            icon="🔍",
            text=(
                "Verify the sender by contacting the organization directly through "
                "their official website — never use contact info from the message itself."
            ),
        ))

    # ── Contextual advice based on flags ──

    if "Requests Personal Info" in flag_labels:
        advice.append(SafetyAdvice(
            icon="🔒",
            text=(
                "Never share passwords, SSN, credit card numbers, or bank details "
                "via email, text, or unfamiliar websites."
            ),
        ))

    if "Money/Prize Claims" in flag_labels or "Too Good To Be True" in flag_labels:
        advice.append(SafetyAdvice(
            icon="💡",
            text=(
                "Legitimate organizations never ask you to pay fees to receive a prize. "
                "If you didn't enter a contest, you didn't win one."
            ),
        ))

    if "Suspicious Links" in flag_labels:
        advice.append(SafetyAdvice(
            icon="🔗",
            text=(
                "Hover over links to check the real URL before clicking. Scammers use "
                "look-alike domains (e.g., paypa1.com instead of paypal.com)."
            ),
        ))

    # ── Scam-type-specific advice ──

    if scam_type.type == "Job Scam":
        advice.append(SafetyAdvice(
            icon="💼",
            text=(
                "Research the company independently. Legitimate employers never ask "
                "for payment or sensitive personal data before hiring."
            ),
        ))

    if scam_type.type == "Phishing":
        advice.append(SafetyAdvice(
            icon="🌐",
            text=(
                "Always navigate to websites by typing the URL directly in your browser "
                "rather than clicking links in messages."
            ),
        ))

    if scam_type.type == "Investment Scam":
        advice.append(SafetyAdvice(
            icon="📊",
            text=(
                "No legitimate investment guarantees returns. Check if the company is "
                "registered with your country's financial regulatory authority."
            ),
        ))

    # ── Recovery advice ──

    if score >= 20:
        advice.append(SafetyAdvice(
            icon="📋",
            text=(
                "If you've already shared personal info, change your passwords immediately "
                "and monitor your accounts for suspicious activity."
            ),
        ))

    # ── Low-risk / safe advice ──

    if score < 40 and len(advice) == 0:
        advice.append(SafetyAdvice(
            icon="✅",
            text="This message looks legitimate, but always be cautious about unexpected requests or links.",
        ))
        advice.append(SafetyAdvice(
            icon="🧠",
            text="General tip: If something feels off, trust your instincts and verify before acting.",
        ))

    return advice
