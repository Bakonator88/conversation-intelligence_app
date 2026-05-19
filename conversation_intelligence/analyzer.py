"""Simple intent analyzer for conversation intelligence."""

from typing import Dict, List


def analyze_intent(text: str) -> Dict[str, object]:
    normalized = text.strip().lower()
    if not normalized:
        return {"intent": "unknown", "confidence": 0.0, "entities": []}

    intents = [
        ("customer_support", ["help", "support", "issue", "problem", "complaint", "question"]),
        ("order_status", ["order", "shipping", "delivery", "track", "tracking"]),
        ("purchase_intent", ["buy", "purchase", "price", "cost", "quote"]),
        ("cancellation", ["cancel", "return", "refund", "stop"]),
        ("feedback", ["feedback", "review", "rate", "suggestion"]),
    ]

    entities: List[str] = []
    for name, keywords in intents:
        matches = [keyword for keyword in keywords if keyword in normalized]
        if matches:
            return {
                "intent": name,
                "confidence": round(0.8 + len(matches) * 0.02, 2),
                "entities": matches,
            }

    return {"intent": "general_inquiry", "confidence": 0.75, "entities": []}
