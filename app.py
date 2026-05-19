#!/usr/bin/env python3
"""Minimal conversation intelligence starter app."""

import argparse

from conversation_intelligence import analyze_intent


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze a short conversation text and detect intent."
    )
    parser.add_argument("text", nargs="+", help="Conversation text to analyze")
    args = parser.parse_args()
    text = " ".join(args.text).strip()

    result = analyze_intent(text)
    print("Input:", text)
    print("Detected intent:", result["intent"])
    print("Confidence:", result["confidence"])
    if result["entities"]:
        print("Matched entities:", ", ".join(result["entities"]))


if __name__ == "__main__":
    main()
