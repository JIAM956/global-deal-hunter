import json
from dataclasses import asdict
from pathlib import Path
from .models import Deal, Category, Verification

def load(path: str | Path) -> list[Deal]:
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    # Tolerate rows previously written by save()/to_dict(), which carry the
    # derived fingerprint/expired fields that Deal does not accept.
    clean = [{k: v for k, v in r.items() if k not in ("fingerprint", "expired")}
             for r in rows]
    return [Deal(**{**r, "category": Category(r["category"]),
                    "verification": Verification(r.get("verification", "unverified"))}) for r in clean]

def dedupe(deals: list[Deal]) -> list[Deal]:
    seen, out = set(), []
    for d in deals:
        if d.fingerprint not in seen:
            seen.add(d.fingerprint); out.append(d)
    return out

_VERIFICATION_RANK = {Verification.UNVERIFIED: 0, Verification.TRUSTED: 1,
                      Verification.OFFICIAL: 2}

def merge(existing: list[Deal], incoming: list[Deal]) -> list[Deal]:
    """Merge a fresh scan export into the stored deals.

    Same fingerprint (title + official URL) keeps the better-verified row,
    so an official-source confirmation replaces a 待核实 placeholder instead
    of duplicating it, and a weaker re-scan never downgrades a verified row.
    """
    by_fp: dict[str, Deal] = {}
    for d in [*existing, *incoming]:
        cur = by_fp.get(d.fingerprint)
        if cur is None or _VERIFICATION_RANK[d.verification] >= _VERIFICATION_RANK[cur.verification]:
            by_fp[d.fingerprint] = d
    return list(by_fp.values())

def save(deals: list[Deal], path: str | Path) -> None:
    """Write deals as plain schema rows (enum values, no derived fields)."""
    rows = []
    for d in deals:
        row = asdict(d)
        row["category"] = d.category.value
        row["verification"] = d.verification.value
        rows.append(row)
    Path(path).write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n",
                          encoding="utf-8")
