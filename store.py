"""Repository layer — the ONLY module containing SQL (Production Doc §4.1).
SQLite WAL now; PostgreSQL later behind this same interface (§2.3 triggers).
Paper/educational only. No live-order surface exists in this codebase.
"""
import json, os, sqlite3
from datetime import datetime, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS instruments(symbol TEXT, market TEXT, name TEXT,
  sector TEXT, isin_or_cik TEXT, listed_from TEXT, listed_to TEXT,
  PRIMARY KEY(market, symbol));
CREATE TABLE IF NOT EXISTS universe_membership(universe TEXT, symbol TEXT,
  valid_from TEXT, valid_to TEXT, source TEXT,
  PRIMARY KEY(universe, symbol, valid_from));
CREATE TABLE IF NOT EXISTS prices_eod(market TEXT, symbol TEXT, date TEXT,
  open REAL, high REAL, low REAL, close REAL, volume REAL,
  deliv_qty REAL, deliv_per REAL, adj_factor REAL DEFAULT 1.0,
  adjustment_status TEXT DEFAULT 'unadjusted', source TEXT, fetched_at TEXT,
  PRIMARY KEY(market, symbol, date));
CREATE TABLE IF NOT EXISTS fundamentals(symbol TEXT, market TEXT,
  period_end TEXT, filed_at TEXT, as_of TEXT, metrics_json TEXT,
  source TEXT, coverage_flags TEXT, PRIMARY KEY(market, symbol, as_of));
CREATE TABLE IF NOT EXISTS ingest_runs(run_id INTEGER PRIMARY KEY AUTOINCREMENT,
  source TEXT, started_at TEXT, finished_at TEXT, status TEXT, files INTEGER,
  rows INTEGER, bad_rows INTEGER, duplicates_skipped TEXT, coverage_json TEXT,
  error TEXT);
CREATE TABLE IF NOT EXISTS audit_log(seq INTEGER PRIMARY KEY AUTOINCREMENT,
  ts TEXT, actor TEXT, event TEXT, payload_json TEXT, prev_hash TEXT, hash TEXT);
CREATE TABLE IF NOT EXISTS trial_log(trial_id INTEGER PRIMARY KEY AUTOINCREMENT,
  exp_id TEXT, variant_desc TEXT, touched_test_data INTEGER, ts TEXT);
CREATE TABLE IF NOT EXISTS evidence_ledger(claim_id TEXT PRIMARY KEY, claim TEXT,
  source_url TEXT, accessed_at TEXT, evidence TEXT, confidence TEXT, status TEXT);
"""

def _now():
    return datetime.now(timezone.utc).isoformat()

class Store:
    def __init__(self, path):
        self.path = path
        if path != ":memory:":
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript(SCHEMA)
        self.db.commit()

    def close(self):
        self.db.close()

    # --- prices: idempotent upsert on natural key (Doc §5.2) ---
    def upsert_prices(self, rows):
        """rows: dicts market,symbol,date,close,volume,deliv_qty,deliv_per,source.
        Re-running the same load yields identical state. Returns rows written."""
        n = 0
        with self.db:
            for r in rows:
                self.db.execute(
                    """INSERT INTO prices_eod(market,symbol,date,open,high,low,close,
                       volume,deliv_qty,deliv_per,source,fetched_at)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?)
                       ON CONFLICT(market,symbol,date) DO UPDATE SET
                       close=excluded.close, volume=excluded.volume,
                       deliv_qty=excluded.deliv_qty, deliv_per=excluded.deliv_per,
                       source=excluded.source, fetched_at=excluded.fetched_at""",
                    (r["market"], r["symbol"], str(r["date"]), r.get("open"),
                     r.get("high"), r.get("low"), r["close"], r.get("volume"),
                     r.get("deliv_qty"), r.get("deliv_per"), r["source"], _now()))
                n += 1
        return n

    def panel(self, market="IN", upto=None):
        """{symbol: [row,...] sorted} — point-in-time: only date <= upto."""
        q = "SELECT * FROM prices_eod WHERE market=?"
        args = [market]
        if upto:
            q += " AND date<=?"; args.append(str(upto))
        q += " ORDER BY symbol, date"
        out = {}
        for r in self.db.execute(q, args):
            out.setdefault(r["symbol"], []).append(dict(r))
        return out

    def sessions(self, market="IN"):
        return [r[0] for r in self.db.execute(
            "SELECT DISTINCT date FROM prices_eod WHERE market=? ORDER BY date",
            (market,))]

    def coverage(self, market="IN"):
        row = self.db.execute(
            """SELECT COUNT(DISTINCT symbol) s, COUNT(DISTINCT date) d,
               COUNT(*) n, MAX(date) mx FROM prices_eod WHERE market=?""",
            (market,)).fetchone()
        return {"symbols": row["s"], "sessions": row["d"], "rows": row["n"],
                "as_of": row["mx"], "survivorship": "biased (today's universe)",
                "adjustment_status": "unadjusted"}

    # --- ingest run bookkeeping ---
    def record_ingest_run(self, source, status, files=0, rows=0, bad_rows=0,
                          duplicates_skipped=None, coverage=None, error=None):
        with self.db:
            cur = self.db.execute(
                """INSERT INTO ingest_runs(source,started_at,finished_at,status,
                   files,rows,bad_rows,duplicates_skipped,coverage_json,error)
                   VALUES(?,?,?,?,?,?,?,?,?,?)""",
                (source, _now(), _now(), status, files, rows, bad_rows,
                 json.dumps(duplicates_skipped or []),
                 json.dumps(coverage or {}), error))
        return cur.lastrowid

    def last_ingest_run(self, source):
        r = self.db.execute(
            "SELECT * FROM ingest_runs WHERE source=? ORDER BY run_id DESC LIMIT 1",
            (source,)).fetchone()
        return dict(r) if r else None
