# conversation-intelligence_app

A minimal conversation intelligence starter app.

## What is included

- `app.py` — command-line entrypoint for text analysis
- `conversation_intelligence/analyzer.py` — simple intent detection logic
- `.gitignore` — Python project ignore rules

## Run locally

1. Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Run the starter app:

```bash
python app.py "I need help with my order"
```

## Example output

```
Input: I need help with my order
Detected intent: customer_support
Confidence: 0.86
Matched entities: help, order
```

## Notes

- This scaffold is intentionally lightweight and uses only the Python standard library.
- Add your own conversation intelligence model or data processing logic to `conversation_intelligence/analyzer.py`.
