"""meetingfossil — decisions, owners, and open questions with timestamps."""
from __future__ import annotations

KINDS = {"decisions", "owners", "open_questions"}


def compile_notes(items: list[dict]) -> dict:
    if not items:
        raise ValueError("items required")
    notes = {kind: [] for kind in KINDS}
    for item in items:
        kind = item.get("kind")
        text = str(item.get("text", "")).strip()
        timestamp = item.get("timestamp")
        if kind not in KINDS:
            raise ValueError("kind must be decisions, owners, or open_questions")
        if not text:
            raise ValueError("text required")
        if not isinstance(timestamp, (int, float)) or isinstance(timestamp, bool) or timestamp < 0:
            raise ValueError("timestamp must be >= 0")
        notes[kind].append({"text": text, "timestamp": timestamp})
    return notes
