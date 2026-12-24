from .models import Deal, Verification

# Truly-free offers outrank trials / deposit-gated / invite-gated ones.
CONDITION_PENALTY = {"trial": 15, "deposit": 25, "volume": 25, "invite": 10, "kyc": 5}
VERIFICATION_BONUS = {Verification.OFFICIAL: 20, Verification.TRUSTED: 10, Verification.UNVERIFIED: 0}

def score(deal: Deal) -> float:
    if deal.is_expired:
        return 0.0
    base = min(deal.value_usd or 0.0, 500.0) / 5.0          # value, capped at 100
    penalty = sum(CONDITION_PENALTY.get(c, 5) for c in deal.conditions)
    return round(max(base - penalty, 0.0) + VERIFICATION_BONUS[deal.verification], 2)

def rank(deals: list[Deal]) -> list[Deal]:
    return sorted((d for d in deals if not d.is_expired), key=score, reverse=True)
