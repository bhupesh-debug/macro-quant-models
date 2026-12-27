"""Data contracts + ingestion validation for NSE Full Bhavcopy cache.
Paper/educational only. Point-in-time: a row dated D may only inform
decisions after D's close."""
import csv, hashlib, os, re
from datetime import datetime

REQUIRED = ["SYMBOL","SERIES","DATE1","CLOSE_PRICE","TTL_TRD_QNTY","DELIV_QTY","DELIV_PER"]
CACHE = os.path.expanduser("~/workspace/indian-market-tracker/nse_delivery_cache")

def load_panel(cache=CACHE):
    """Return (panel, report). panel: {symbol: [row,...] sorted by date}.
    Holiday-duplicate guard: byte-identical files keep earliest date only."""
    files = sorted(f for f in os.listdir(cache) if f.endswith(".csv"))
    seen_hash, panel, report = {}, {}, {"files":0,"duplicates_skipped":[],"rows":0,
                                       "bad_rows":0,"dates":[]}
    for fn in files:
        path = os.path.join(cache, fn)
        h = hashlib.md5(open(path,"rb").read()).hexdigest()
        m = re.search(r"(\d{8})", fn)
        fdate = datetime.strptime(m.group(1), "%d%m%Y").date() if m else None
        if h in seen_hash:
            report["duplicates_skipped"].append((fn, "identical to "+seen_hash[h]))
            continue
        seen_hash[h] = fn; report["files"] += 1
        with open(path, newline="", encoding="utf-8", errors="replace") as fh:
            rd = csv.DictReader(fh)
            rd.fieldnames = [c.strip() for c in (rd.fieldnames or [])]
            missing = [c for c in REQUIRED if c not in rd.fieldnames]
            if missing: raise ValueError(f"{fn}: missing columns {missing}")
            for r in rd:
                r = {k.strip(): (v.strip() if isinstance(v,str) else v) for k,v in r.items()}
                if r["SERIES"] != "EQ": continue
                try:
                    row = {"date": datetime.strptime(r["DATE1"], "%d-%b-%Y").date(),
                           "close": float(r["CLOSE_PRICE"]),
                           "volume": float(r["TTL_TRD_QNTY"] or 0),
                           "deliv_qty": float(r["DELIV_QTY"] or 0),
                           "deliv_per": float(r["DELIV_PER"] or 0)}
                    assert row["close"] > 0
                except Exception:
                    report["bad_rows"] += 1; continue
                if fdate and row["date"] != fdate:
                    report["bad_rows"] += 1; continue
                panel.setdefault(r["SYMBOL"], []).append(row); report["rows"] += 1
    for s in panel: panel[s].sort(key=lambda x: x["date"])
    report["dates"] = sorted({r["date"] for v in panel.values() for r in v})
    report["symbols"] = len(panel)
    return panel, report

def sessions(panel): return sorted({r["date"] for v in panel.values() for r in v})
