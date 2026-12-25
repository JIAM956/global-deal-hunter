from deal_hunter.models import Deal, Category, Verification
from deal_hunter.scoring import score, rank
from deal_hunter.store import dedupe

def mk(**kw):
    base = dict(title="T", category=Category.AI, summary="s",
                official_url="https://example.com", source_url="https://example.com")
    return Deal(**{**base, **kw})

def test_free_official_outranks_trial_unverified():
    free = mk(value_usd=50, verification=Verification.OFFICIAL)
    trial = mk(title="U", value_usd=50, conditions=["trial"])
    assert rank([trial, free])[0] is free

def test_expired_scores_zero_and_is_filtered():
    old = mk(value_usd=500, ends_at="2000-01-01T00:00:00Z")
    assert score(old) == 0.0 and rank([old]) == []

def test_dedupe_by_fingerprint():
    assert len(dedupe([mk(), mk()])) == 1

from deal_hunter.store import load, merge, save

def test_merge_upgrades_verification_without_duplicating():
    weak = mk(verification=Verification.UNVERIFIED)
    strong = mk(verification=Verification.OFFICIAL)
    merged = merge([weak], [strong])
    assert len(merged) == 1 and merged[0].verification is Verification.OFFICIAL
    # A weaker re-scan must not downgrade the verified row.
    assert merge([strong], [weak])[0].verification is Verification.OFFICIAL

def test_save_load_round_trip(tmp_path):
    deals = [mk(title="示例", verification=Verification.TRUSTED, value_usd=10)]
    out = tmp_path / "deals.json"
    save(deals, out)
    loaded = load(out)
    assert len(loaded) == 1
    assert loaded[0].title == "示例"
    assert loaded[0].verification is Verification.TRUSTED
