#!/usr/bin/env python3
"""Summarize expenses by month and category."""
import argparse, csv, json, sys
from collections import defaultdict

def summary(rows, month=None):
    selected = [r for r in rows if not month or str(r.get("date", "")).startswith(month)]
    totals = defaultdict(float)
    for r in selected:
        try: totals[str(r.get("category", "Uncategorized"))] += float(r.get("amount", 0))
        except (TypeError, ValueError): pass
    return {"count": len(selected), "total": sum(totals.values()), "by_category": dict(sorted(totals.items(), key=lambda x: -x[1]))}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("input", nargs="?", help="CSV or JSON file; stdin when omitted"); p.add_argument("--month"); a=p.parse_args()
    text=open(a.input, encoding="utf-8").read() if a.input else sys.stdin.read()
    rows=json.loads(text) if (a.input or "").lower().endswith(".json") else list(csv.DictReader(text.splitlines()))
    print(json.dumps(summary(rows, a.month), indent=2)); return 0
if __name__ == "__main__": raise SystemExit(main())
