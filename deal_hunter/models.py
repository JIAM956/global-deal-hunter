from __future__ import annotations
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from enum import Enum
import hashlib

class Category(str, Enum):
    AI = "ai"; CRYPTO = "crypto"; CARD = "card"; BANKING = "banking"
    VPS = "vps"; SOFTWARE = "software"; OTHER = "other"

class Verification(str, Enum):
    OFFICIAL = "official"      # confirmed on the provider's own page
    TRUSTED = "trusted"        # reputable third-party source
    UNVERIFIED = "unverified"  # 待核实 — never presented as fact

@dataclass
class Deal:
    title: str
    category: Category
    summary: str
    official_url: str
    source_url: str
    verification: Verification = Verification.UNVERIFIED
    value_usd: float | None = None
    conditions: list[str] = field(default_factory=list)  # e.g. ["trial", "deposit", "invite"]
    regions: list[str] = field(default_factory=list)
    starts_at: str | None = None
    ends_at: str | None = None
    steps: list[str] = field(default_factory=list)
    risks: str = ""
    last_verified_at: str | None = None

    @property
    def fingerprint(self) -> str:
        raw = f"{self.title.strip().lower()}|{self.official_url.strip().lower()}"
        return hashlib.sha256(raw.encode()).hexdigest()[:16]

    @property
    def is_expired(self) -> bool:
        if not self.ends_at:
            return False
        end = datetime.fromisoformat(self.ends_at.replace("Z", "+00:00"))
        return end < datetime.now(timezone.utc)

    def to_dict(self) -> dict:
        d = asdict(self); d["fingerprint"] = self.fingerprint; d["expired"] = self.is_expired
        return d
