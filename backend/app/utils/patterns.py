"""
Scam Pattern Definitions.

Each category contains regex patterns, a weight for scoring,
and metadata for user-facing explanations.
Patterns are designed to catch common scam tactics across
emails, texts, WhatsApp messages, job offers, and payment alerts.
"""

import re

# ── Pattern Categories ──

SCAM_PATTERNS: dict[str, dict] = {
    "urgency": {
        "label": "Urgency Tactics",
        "weight": 15,
        "description": "Creates false urgency to pressure quick action without thinking",
        "patterns": [
            re.compile(r"\b(immediately|urgent|right now|act now|hurry|fast|quick|asap|time.?sensitive)\b", re.I),
            re.compile(r"\b(within \d+ (hours?|minutes?|days?))\b", re.I),
            re.compile(r"\b(expires?|expiring|deadline|limited time|last chance|final notice)\b", re.I),
            re.compile(r"\b(don'?t (wait|delay|ignore|miss))\b", re.I),
            re.compile(r"\b(before it'?s too late|running out of time)\b", re.I),
            re.compile(r"\b(account.{0,20}(suspend|restrict|terminat|clos|delet|lock))", re.I),
        ],
    },
    "threats": {
        "label": "Threats & Fear",
        "weight": 12,
        "description": "Uses threats and fear to manipulate you into acting",
        "patterns": [
            re.compile(r"\b(suspend|restrict|terminat|delet|clos|lock|freez|block|disabl)(ed|ing|ion)?\b", re.I),
            re.compile(r"\b(permanent(ly)?|irreversib|cannot be (undo|revers))\b", re.I),
            re.compile(r"\b(legal action|law enforcement|prosecut|lawsuit|penalty|fine)\b", re.I),
            re.compile(r"\b(compromised|breach|unauthorized|hack|stolen)\b", re.I),
            re.compile(r"\b(failure to (respond|comply|verify))\b", re.I),
        ],
    },
    "personal_info": {
        "label": "Requests Personal Info",
        "weight": 18,
        "description": "Asks for sensitive personal or financial data that legitimate orgs rarely request via message",
        "patterns": [
            re.compile(r"\b(social security|ssn|ss#|tax.?id)\b", re.I),
            re.compile(r"\b(credit card|debit card|card number|cvv|expir(y|ation))\b", re.I),
            re.compile(r"\b(bank (account|details|information|routing))\b", re.I),
            re.compile(r"\b(passport|driver'?s? licen[sc]e|national id)\b", re.I),
            re.compile(r"\b(password|pin|security (code|question|answer))\b", re.I),
            re.compile(r"\b(date of birth|dob|mother'?s? maiden)\b", re.I),
            re.compile(r"\b(send.{0,20}(copy|scan|photo).{0,20}(id|identity|passport|licen))", re.I),
        ],
    },
    "suspicious_links": {
        "label": "Suspicious Links",
        "weight": 14,
        "description": "Contains suspicious or deceptive URLs that may lead to phishing sites",
        "patterns": [
            re.compile(r"https?://[^\s]*\.(xyz|top|click|gq|cf|tk|ml|ga|buzz|icu|cam|info|biz)\b", re.I),
            re.compile(r"https?://[^\s]*(verify|secure|login|account|update|confirm)[^\s]*\.[^\s]+", re.I),
            re.compile(r"(click here|click below|tap here|follow this link|visit this)", re.I),
            re.compile(r"https?://[^\s]*-[^\s]*\.(com|net|org)", re.I),
            re.compile(r"https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"),
            re.compile(r"https?://[^\s]*(dispute|refund|cancel|claim)[^\s]*\.[^\s]+", re.I),
        ],
    },
    "money": {
        "label": "Money / Prize Claims",
        "weight": 14,
        "description": "Promises money or prizes to lure victims into providing info or paying fees",
        "patterns": [
            re.compile(r"\$\d{1,3}(,\d{3})+(\.\d{2})?"),
            re.compile(r"\b(won|winner|winning|prize|reward|lottery|jackpot|million|billion)\b", re.I),
            re.compile(r"\b(free money|cash prize|gift card|inheritance|beneficiary)\b", re.I),
            re.compile(r"\b(congratulations|congrats)(!|\.|\s)", re.I),
            re.compile(r"\b(claim|collect|receive) (your|the) (prize|money|fund|payment|reward)\b", re.I),
            re.compile(r"\b(processing fee|handling fee|shipping fee|tax fee|advance fee)\b", re.I),
        ],
    },
    "impersonation": {
        "label": "Brand Impersonation",
        "weight": 12,
        "description": "Pretends to be from a trusted organization to gain your trust",
        "patterns": [
            re.compile(
                r"\b(apple|google|microsoft|amazon|paypal|netflix|facebook|meta|instagram|whatsapp)\b"
                r".{0,50}\b(security|team|support|center|service|department)\b",
                re.I,
            ),
            re.compile(r"\b(dear (valued|loyal)? ?(customer|member|user|client))\b", re.I),
            re.compile(r"\b(official|authorized|verified) (notice|notification|communication|message)\b", re.I),
            re.compile(r"\b(this is an? automated (message|notification|email|alert))\b", re.I),
            re.compile(r"sent from (my )?(iphone|ipad|samsung|android)", re.I),
        ],
    },
    "too_good": {
        "label": "Too Good To Be True",
        "weight": 10,
        "description": "Makes unrealistic promises that are designed to hook victims",
        "patterns": [
            re.compile(r"\$\d+/(hour|hr|day|week)", re.I),
            re.compile(r"\b(no experience|no skills?|no qualifications?|anyone can)\b", re.I),
            re.compile(r"\b(work.{0,10}from.{0,10}home|remote.{0,10}position|flexible hours)\b.*\b(earn|make|salary)", re.I),
            re.compile(r"\b(guarantee|100%|risk.?free|double your)\b", re.I),
            re.compile(r"\b(secret|exclusive|selected|chosen|lucky)\b", re.I),
            re.compile(r"\b(start (immediately|today|now|earning))\b", re.I),
        ],
    },
    "grammar": {
        "label": "Poor Grammar / Formatting",
        "weight": 5,
        "description": "Excessive punctuation, caps, or emojis typical of scam messages",
        "patterns": [
            re.compile(r"[!]{2,}"),
            re.compile(r"[?]{2,}"),
            re.compile(r"[A-Z]{5,}"),
            re.compile(r"🎉{2,}|🎊{2,}|💰{2,}|🔥{2,}"),
            re.compile(r"\${2,}"),
        ],
    },
}


# ── Scam Type Classifiers ──

SCAM_TYPES: list[dict] = [
    {"type": "Phishing", "icon": "🎣", "pattern": re.compile(r"\b(verify|login|account|password|security|update your|confirm your)\b", re.I)},
    {"type": "Lottery / Prize Scam", "icon": "🎰", "pattern": re.compile(r"\b(lottery|winner|prize|won|jackpot|congratulations|selected)\b", re.I)},
    {"type": "Job Scam", "icon": "💼", "pattern": re.compile(r"\b(recruiter|position|job|hiring|salary|work from home|remote.*earn)\b", re.I)},
    {"type": "Payment Fraud", "icon": "💳", "pattern": re.compile(r"\b(transaction|payment|paypal|bank|transfer|charged|invoice|refund)\b", re.I)},
    {"type": "Tech Support Scam", "icon": "🖥️", "pattern": re.compile(r"\b(virus|malware|infected|tech support|call.*fix|microsoft.*support)\b", re.I)},
    {"type": "Romance Scam", "icon": "💕", "pattern": re.compile(r"\b(love|darling|sweetheart|lonely|meet|overseas.*money|send.*gift)\b", re.I)},
    {"type": "Investment Scam", "icon": "📈", "pattern": re.compile(r"\b(invest|crypto|bitcoin|forex|trading|guaranteed return|double your)\b", re.I)},
    {"type": "Advance Fee Fraud", "icon": "💰", "pattern": re.compile(r"\b(inheritance|beneficiary|prince|barrister|unclaimed|processing fee)\b", re.I)},
]


# ── Example Messages for Testing ──

EXAMPLE_MESSAGES: dict[str, dict] = {
    "phishing": {
        "label": "Phishing Email",
        "icon": "📧",
        "message": (
            "Dear Valued Customer,\n\n"
            "We have detected unusual activity on your account. Your Apple ID has been "
            "compromised and your account will be suspended within 24 hours unless you "
            "verify your identity immediately.\n\n"
            "Click here to verify: http://apple-id-verify.security-check.com/login\n\n"
            "You must provide your:\n"
            "- Full name and date of birth\n"
            "- Credit card number\n"
            "- Social Security Number\n"
            "- Account password\n\n"
            "Failure to respond will result in permanent account deletion.\n\n"
            "Regards,\nApple Security Team"
        ),
    },
    "lottery": {
        "label": "Lottery Scam",
        "icon": "🎰",
        "message": (
            "CONGRATULATIONS!!! 🎉🎉🎉\n\n"
            "You have been selected as the WINNER of the Microsoft International Email "
            "Lottery! Your email address was randomly selected from over 10 million entries.\n\n"
            "You have won: $2,500,000.00 (TWO MILLION FIVE HUNDRED THOUSAND US DOLLARS)\n\n"
            "Reference Number: MSL/2024/WIN/7742\nBatch Number: 14/0017/IPD\n\n"
            "To claim your prize, contact our agent immediately:\n"
            "Dr. James Williams\nEmail: claims@micro-lottery-pay.com\n"
            "Phone: +44 7031 927483\n\n"
            "You must respond within 48 hours or your prize will be forfeited. "
            "A processing fee of $150 is required to release your funds.\n\n"
            "Congratulations again!\nMicrosoft Awards Committee"
        ),
    },
    "job": {
        "label": "Fake Job Offer",
        "icon": "💼",
        "message": (
            "Hi there!\n\n"
            "I found your profile online and I'm impressed! I'm a recruiter at Google "
            "and we have an urgent opening for a Data Entry Specialist - Work From Home position.\n\n"
            "Salary: $85/hour (part-time, flexible hours)\nNo experience needed!\n"
            "Start immediately!\n\n"
            "All you need to do is:\n"
            "1. Send us a copy of your ID and bank details for direct deposit setup\n"
            "2. Pay a $200 training material fee (refundable after first week)\n"
            "3. Download our proprietary software from this link: http://google-jobs-portal.biz/apply\n\n"
            "This position fills fast so act now! Reply to this WhatsApp: +1-555-0199\n\n"
            "Best,\nSarah Johnson\nSenior Recruiter, Google HR\nSent from my iPhone"
        ),
    },
    "payment": {
        "label": "Payment Fraud",
        "icon": "💳",
        "message": (
            "ALERT: Your PayPal account has been limited!\n\n"
            "Someone tried to log into your account from an unrecognized device in Russia.\n\n"
            "Transaction ID: #PP-389274692\nAmount: $499.99\nStatus: PENDING\n\n"
            "If this wasn't you, you must cancel this transaction immediately to avoid "
            "being charged.\n\n"
            "CANCEL NOW → http://paypal-secure.dispute-center.net/cancel\n\n"
            "If you do not respond within 2 hours, the transaction will be processed "
            "and cannot be reversed.\n\n"
            "Do NOT ignore this message.\n\n"
            "PayPal Security Center\nThis is an automated notification."
        ),
    },
    "safe": {
        "label": "Safe Message",
        "icon": "✅",
        "message": (
            "Hi Sarah,\n\n"
            "Thanks for sending over the meeting notes from yesterday's call. I've reviewed "
            "the project timeline and everything looks good on my end.\n\n"
            "Could we schedule a quick 15-minute sync this Thursday at 2pm to discuss the "
            "design mockups? I want to make sure we're aligned before the client presentation "
            "next week.\n\n"
            "Also, don't forget - the team lunch is Friday at noon at that Italian place on "
            "Main Street. Let me know if you have any dietary restrictions.\n\n"
            "Best,\nMike"
        ),
    },
}
