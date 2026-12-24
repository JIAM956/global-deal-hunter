import argparse, json
from .store import load, dedupe
from .scoring import rank, score

def main() -> None:
    ap = argparse.ArgumentParser(prog="deal-hunter", description="GLOBAL DEAL HUNTER — verified global deals, ranked.")
    ap.add_argument("data", nargs="?", default="data/sample_deals.json")
    ap.add_argument("--category", choices=["ai","crypto","card","banking","vps","software","other"])
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    deals = rank(dedupe(load(args.data)))
    if args.category:
        deals = [d for d in deals if d.category.value == args.category]
    if args.json:
        print(json.dumps([{**d.to_dict(), "score": score(d)} for d in deals], ensure_ascii=False, indent=2))
        return
    for d in deals:
        flag = {"official": "官方", "trusted": "可信", "unverified": "待核实"}[d.verification.value]
        cond = "/".join(d.conditions) or "免费"
        print(f"[{score(d):6.1f}] ({flag}·{cond}) {d.title} — {d.summary}  {d.official_url}")

if __name__ == "__main__":
    main()
