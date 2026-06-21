"""
Public rule-engine stub.
Production rules (FRAUD_PATTERNS=11 groups, HIGH_RISK_RULES=17 items,
SENSITIVE_TERM_WEIGHTS=13 items, AI_STYLE_PATTERNS=3 groups, total 44)
and their full patterns/weights are withheld.
"""


def rule_based_risk_check(text: str) -> dict:
    """
    Public rule-engine stub.

    The production system uses 44 rules/patterns/weight-items across:
    - 11 fraud pattern groups (keyword regex matching)
    - 17 high-risk rules (context-based escalation)
    - 13 sensitive term weights (TF-IDF style scoring)
    - 3 AI-generated-style pattern groups (GPT-like text detection)

    Full production rules and weights are withheld for security reasons
    (public disclosure would enable adversarial evasion).
    """
    return {
        "risk_level": "unknown",
        "risk_score": 0.0,
        "matched_rules": [],
        "matched_patterns": [],
        "note": "Public demo does not include production rules."
    }
