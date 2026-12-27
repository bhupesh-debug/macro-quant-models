"""Fundamental quality engine v1 from fundamentals_cache.json (yfinance).
Missing = neutral (0), never fabricated. Point-in-time warning: cache is
as-of fetch date; using it for earlier backtests is look-ahead — the
validation harness flags this."""
import json, os
CACHE = os.path.expanduser("~/workspace/indian-market-tracker/fundamentals_cache.json")

def load():
    d = json.load(open(CACHE)); return d["fetched"], d["source"], d["data"]

def quality_score(f):
    """-4..+5 style gate mirroring Top1 HTML. Returns (score, reasons)."""
    s, why = 0.0, []
    def add(cond, pts, label):
        nonlocal s
        if cond is None: why.append(label+":missing=neutral")
        elif cond: s += pts; why.append(f"{label}:+{pts}")
        else: s -= pts/2; why.append(f"{label}:-{pts/2}")
    roe, de, mg, gr = f.get("roe"), f.get("de"), f.get("margin"), f.get("rev_growth")
    add(None if roe is None else roe > 0.15, 1.5, "ROE>15%")
    # yfinance D/E is percent-like for many names; >200 treated as extreme leverage flag
    add(None if de is None else de < 100, 1.0, "D/E<100")
    add(None if mg is None else mg > 0.10, 1.0, "margin>10%")
    add(None if gr is None else gr > 0, 1.0, "rev_growth>0")
    add(None if f.get("mcap") is None else f["mcap"] > 5e10, 0.5, "mcap>Rs5000cr")
    return round(s, 2), why

def coverage(data):
    keys = ["roe","de","margin","rev_growth","mcap","target","earnings"]
    n = len(data)
    return {k: round(100*sum(1 for v in data.values() if v.get(k) is not None)/n,1)
            for k in keys} | {"n": n}
