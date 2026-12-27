"""NSE Full Bhavcopy ingest — idempotent, holiday-duplicate guard formalised
(Production Doc §5.2/§5.7). Local files only in M1 (fetch stays polite/cached
upstream); raw files are never redistributed (DATA_LICENCE.md).
Contract: required columns, EQ series, row-date must equal file-date,
bad rows counted; run fails if a required column is missing or bad>1%.
"""
import csv, hashlib, os, re
from datetime import datetime

REQUIRED = ["SYMBOL", "SERIES", "DATE1", "CLOSE_PRICE", "TTL_TRD_QNTY",
            "DELIV_QTY", "DELIV_PER"]
CONTRACT_VERSION = "nse_full_bhavcopy/v1"
SOURCE = "nse_full_bhavcopy"
LICENCE_LABEL = "personal/research; raw not redistributed"

def parse_file(path):
    """Return (rows, bad_rows). Raises ValueError on missing required column."""
    m = re.search(r"(\d{8})", os.path.basename(path))
    fdate = datetime.strptime(m.group(1), "%d%m%Y").date() if m else None
    rows, bad = [], 0
    with open(path, newline="", encoding="utf-8", errors="replace") as fh:
        rd = csv.DictReader(fh)
        rd.fieldnames = [c.strip() for c in (rd.fieldnames or [])]
        missing = [c for c in REQUIRED if c not in rd.fieldnames]
        if missing:
            raise ValueError(f"{os.path.basename(path)}: missing columns {missing}")
        for raw in rd:
            r = {k.strip(): (v.strip() if isinstance(v, str) else v)
                 for k, v in raw.items() if k}
            if r.get("SERIES") != "EQ":
                continue
            try:
                d = datetime.strptime(r["DATE1"], "%d-%b-%Y").date()
                row = {"market": "IN", "symbol": r["SYMBOL"], "date": d.isoformat(),
                       "close": float(r["CLOSE_PRICE"]),
                       "volume": float(r["TTL_TRD_QNTY"] or 0),
                       "deliv_qty": float(r["DELIV_QTY"] or 0),
                       "deliv_per": float(r["DELIV_PER"] or 0),
                       "source": SOURCE}
                assert row["close"] > 0
            except Exception:
                bad += 1; continue
            if fdate and d != fdate:      # holiday placeholder / mismatch
                bad += 1; continue
            rows.append(row)
    return rows, bad

def ingest_dir(store, directory):
    """Ingest every sec_bhavdata_full_*.csv in directory into store.
    Holiday-duplicate guard: byte-identical file (sha256) under a new date is
    skipped, earliest kept, recorded. Idempotent: re-run = identical state.
    Returns report dict; also writes an ingest_runs row."""
    files = sorted(f for f in os.listdir(directory) if f.endswith(".csv"))
    seen, report = {}, {"files": 0, "rows": 0, "bad_rows": 0,
                        "duplicates_skipped": [], "contract": CONTRACT_VERSION,
                        "licence_label": LICENCE_LABEL}
    try:
        for fn in files:
            path = os.path.join(directory, fn)
            h = hashlib.sha256(open(path, "rb").read()).hexdigest()
            if h in seen:
                report["duplicates_skipped"].append(
                    {"file": fn, "identical_to": seen[h]})
                continue
            seen[h] = fn
            rows, bad = parse_file(path)
            total = len(rows) + bad
            if total and bad / total > 0.01:
                raise ValueError(f"{fn}: bad_rows {bad}/{total} > 1% gate")
            report["rows"] += store.upsert_prices(rows)
            report["bad_rows"] += bad
            report["files"] += 1
        report["coverage"] = store.coverage("IN")
        status = "partial" if report["duplicates_skipped"] else "ok"
        store.record_ingest_run(SOURCE, status, report["files"], report["rows"],
                                report["bad_rows"], report["duplicates_skipped"],
                                report["coverage"])
        report["status"] = status
        return report
    except Exception as e:
        store.record_ingest_run(SOURCE, "failed", report["files"],
                                report["rows"], report["bad_rows"],
                                report["duplicates_skipped"], error=str(e))
        raise
