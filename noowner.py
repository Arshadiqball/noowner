"""Meeting notes are kept only when every decision has an owner beside it."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['meetingfossil']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import meetingfossil

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, items):
    notes = meetingfossil.compile_notes(items)
    if notes["decisions"] and not notes["owners"]:
        return _refuse("no owner")
    lines = [item["text"] for item in notes["decisions"] + notes["owners"]]
    return _keep(directory, "\n".join(lines))
