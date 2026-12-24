import json
from pathlib import Path
from .models import Deal, Category, Verification

def load(path: str | Path) -> list[Deal]:
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    return [Deal(**{**r, "category": Category(r["category"]),
                    "verification": Verification(r.get("verification", "unverified"))}) for r in rows]

def dedupe(deals: list[Deal]) -> list[Deal]:
    seen, out = set(), []
    for d in deals:
        if d.fingerprint not in seen:
            seen.add(d.fingerprint); out.append(d)
    return out
