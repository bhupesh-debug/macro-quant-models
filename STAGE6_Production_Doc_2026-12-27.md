# Stage 6 — Production Engineering Document
## AI Quant Research Academy + Lab · 27 Dec 2026 · paper/educational only, not advice

**Companion:** PRD (written in parallel; referenced here generically as "PRD §" — product scope, personas, P0/P1/P2 and acceptance criteria live there; this document is the engineering counterpart and does not restate or invent PRD section numbers).
**Direction locked (user, 27 Dec 2026):** both Academy + Lab, India + USA, hybrid data, beginner-to-professional, free-first (₹0–1,000 initial). **Stage 5 verdict: GO both, Lab-first MVP.**
**Inputs:** Stage 1 evidence ledger, Stage 2 knowledge map, Stage 3 course (68 lessons), Stage 4 labs (Experiments 1–3 run), Stage 5 simulations/feasibility (pre-registered delivery≥30 test, Monte Carlo, paper prototype), existing code inspected 27 Dec 2026 (see §0).

---

## 0. What exists today (inspected, not assumed)

| Asset | Location | State |
|---|---|---|
| Lab core (stdlib-only Python) | `~/workspace/stock-market-class/lab/` — `data_contracts.py` (50 lines), `fundamentals.py` (32), `screener.py` (26), `backtest.py` (57), `validation.py` (26), `montecarlo.py` (31), `paper.py` (77), runners `run_experiments.py` / `run_stage5.py` | Working; **12/12 tests pass** (`tests/test_lab.py` 8 + `tests/test_stage5.py` 4) |
| Reproduction fixture | Dec 24, 2026 screen from cached bhavcopy | **★28, extreme-print 4 — exact match** to Top 1% Screener baseline (Stage 4) |
| Pre-registration artefact | `lab/PREREG_delivery30_2026-12-27.md` (sha256 `d8382484…26a7d`) + `lab/results/stage5.json` | Written before fetching test data; decision rule met, gated expectancy ≈0.00%/trade — filter, not edge |
| Paper prototype | `lab/paper.py` + `lab/results/paper_audit.jsonl` | ₹10L virtual, max-positions / max-position-% / daily-loss kill-switch in code, append-only JSONL audit. **No broker/live-order surface exists in the module — this stays true in MVP (§3.4)** |
| History cache | `lab/data_history/` — 42 NSE Full Bhavcopy files, 1 Oct–27 Nov 2026 (~17 MB); tracker `nse_delivery_cache/` — 20 files, 30 Nov–24 Dec (+ Dec 25 holiday duplicate, guard-skipped) | 38 + 19 usable sessions, 496 Nifty-500 symbols, 0 bad rows |
| Top 1% Screener | Space `top-1-screener` (auto-refresh weekday evenings IST) + `~/workspace/your_files/Top1_Screener.html` (2.9 MB single file, Dec 24 data) | Production-proven UI patterns: ★/Darvas/CPR/F&O PCR, BUY/SELL/IGNORE zones, Sectorwise, MF NAV, Indices GTT, ROCE-40, bhavcopy date-changer. HTML live-update is CORS-blocked (labelled); Space is always-current |
| Tracker | `~/workspace/indian-market-tracker/` — `build_tracker.py` (666 lines), `accumulation.py` (211, ★ definition), `patterns.py` (580, deterministic chart patterns, weak backtest labelled), `fundamentals_cache.json` (108 KB, yfinance, as-of 26 Dec 2026), `screener_sectorwise_cache.json` (159 KB), `universe_nifty500.csv` | Weekday refresh cron running; Darvas box = prior 60 sessions |
| Fundamentals coverage | Stage 4 measurement, n=500 | margin/growth 99.4%, ROE 96%, D/E 92%, analyst targets 92%, **earnings dates 51.4%** — no flag ≠ no results |

**Known limits carried into engineering (do not paper over):** 57 sessions total history is far too short for strategy conclusions; universe is today's Nifty 500 (survivorship-biased, labelled everywhere); fundamentals cache is a single as-of snapshot (using it in earlier backtests = look-ahead, Exp 6 blocked); close-price fills; basket equity curve uses a 5%-position sequential approximation (stated in code); quality score has many 5.0 ties (percentile ranking pending); yfinance D/E is percent-like and inconsistent for financials (flagged in code); USA side is specified, not built.

**Runtime reality (this VM):** planning baseline per task brief — 1.5 shared CPU, ~6 GB RAM, no GPU, **servers do not survive VM restart** (OmniRoute/FreeLLMAPI precedent: sticky-bit fix lost on replacement, restart is manual). Observed 27 Dec: Python 3.12.3, pandas 2.1.4 / NumPy 1.26.4 / Plotly 5.15.0 installed, Streamlit/FastAPI **not** installed, memory heavily committed (~0.4 GB available at inspection), 130 GB disk free. Design consequence: batch-first, single-process, no always-on assumption, everything restartable from disk state (§9.2).

---

## 1. Engineering principles (non-negotiable, from Stages 1–5)

1. **Paper-only boundary.** MVP contains no live-order code path — not disabled, *absent*. No broker SDK dependency, no order-placement endpoint, no credential fields for brokers. Enforced by CI grep gate + dependency allowlist (§8.6, §9.4). Any future live surface is a separate product decision behind SEBI retail-algo / broker-empanelment gates (Stage 1 §A) and is out of scope here.
2. **Success = reproducibility + coverage, never returns.** Dashboards, logs and release gates report: reproduction-fixture pass, data coverage %, as-of staleness, leakage-test pass, trial counts, paper-session count. Strategy P&L is displayed only with benchmark, costs, sample size and limitations attached (Stage 5 §1 is the template).
3. **Pre-registration + trial log are P0 features**, not documentation habits (§6.3). Every confirmatory test hashes its hypothesis/rules/decision rule *before* touching test data; every variant tried increments a disclosed trial counter.
4. **Data-licensing labels are P0** (§5.6). Every dataset and every screen carries source, licence basis, as-of, coverage, partial/blocked status. Missing = neutral/flagged, **never fabricated, never imputed silently**.
5. **Point-in-time or labelled.** A row dated D informs decisions only after D's close. Fundamentals join on filing/as-of date, never fetch date retroactively. Survivorship bias is stated wherever today's universe touches past dates.
6. **Free-first, boring tech.** ₹0–1,000 initial spend. Prefer stdlib + a short pinned dependency list over frameworks. Every dependency must justify itself against the VM constraints.
7. **One-command reproduction.** Any published number reruns from frozen inputs with one command (`make reproduce` / `python -m lab.run_stage5` pattern already proven).

---

## 2. Tech stack (free-first) + alternatives rejected

### 2.1 Chosen stack

| Layer | Choice | Justification |
|---|---|---|
| Language | **Python 3.12** | Existing lab/tracker/screener all Python; learner audience; pandas ecosystem; stdlib core already proven |
| Core compute | **Stdlib first** (csv/json/hashlib/statistics) for contracts, screener, backtest, validation, paper — as today; **pandas/NumPy** only where vectorisation pays (panel joins, percentile ranks, USA universe) | Lab runs today with zero installs; keeps CI fast and the VM memory footprint small; pandas is already installed (2.1.4) |
| Storage MVP | **SQLite** (single file, WAL mode) + immutable raw-file store on disk | Zero admin, zero cost, transactional, survives restart, trivially backed up (copy file); data volume is tiny (500 symbols × ~250 sessions/yr ≈ 125k rows/yr/market) |
| Storage scale path | **PostgreSQL** when multi-user writes / concurrent API load arrive (§2.3 triggers) | Same SQL dialect subset if we avoid SQLite-isms; migration is a dump/load + connection-string change behind the repository layer |
| API | **FastAPI + Pydantic** (new dependency, pinned) | Typed contracts double as API docs; async not required but harmless; small footprint vs Django. *Alternative if dependency weight matters: stdlib `http.server` is rejected — no validation, no OpenAPI, hand-rolled routing is where bugs breed* |
| Frontend MVP | **Streamlit** for Lab internal/learner UI + **static HTML export** (existing Top1 pattern) for shareable snapshots | Streamlit = Python-only, fastest path from lab modules to UI, free; static export already proven (2.9 MB single file, zero dependencies, CORS limits labelled). See §2.2 for the honest trade-off |
| Charts | **Plotly** (installed, 5.15.0) | Interactive equity/drawdown/scatter in Streamlit and static export from one codebase; free |
| Pine Script | **Export pack** (`.pine` files generated from strategy definitions + replication notes) | TradingView is where learners prototype; export is text generation, no runtime cost; emulator-default traps taught explicitly (Stage 5 §4) |
| Scheduling | **cron / Muse scheduled jobs** (existing weekday-refresh pattern) → later APScheduler in-process only if hosting changes | Already running for tracker/screener; no new infra; jobs must be idempotent because restarts happen (§4.5) |
| Packaging | **Docker** (single image, `python:3.12-slim`) + `docker compose` for app+DB when Postgres arrives | Reproducible env off-VM; image is also the deployment unit for free-tier hosts. On this VM Docker is optional — venv + pinned `requirements.txt` is the MVP path (RAM) |
| Version control / CI | **Git + GitHub** (user's `bhupesh-debug` pattern; user creates empty repo first, per standing rule) + GitHub Actions free tier | Existing workflow; Actions minutes free for public/small private use — verify current quota at setup |
| Testing | **unittest** (existing 12 tests) → **pytest** when fixtures/parametrisation justify it | Don't churn what passes; pytest adoption is a milestone task, not a rewrite |
| AI assistant | Provider-abstracted LLM calls (§5.4), free tiers first, hard token/cost caps | Cited research help only; never source of truth (Stage 1 §A) |

### 2.2 Streamlit vs web framework — decision and exit ramp

**MVP: Streamlit.** Reasons: single Python codebase shared with lab modules (no JS build, no CORS class of bugs — the Top1 HTML CORS block is the cautionary tale), auth can be bolted on simply for single-user, Plotly native, deployable free (Streamlit Community Cloud / HF Spaces class hosts — verify terms/quotas at signup, §9.2).

**Honest limits:** Streamlit reruns the script per interaction (fine at 500-row tables, poor at heavy compute — mitigate with `st.cache_data` + precomputed snapshots); limited custom UX/branding; multi-user session isolation is basic; SEO/public marketing pages don't belong in it.

**Exit ramp (pre-committed, not vague):** the API layer (§7.2) is built *first* and Streamlit consumes it like any client. When any trigger fires — public multi-user launch, custom Academy lesson player, mobile UX requirement, Streamlit Cloud limits hit — build a **Next.js/React frontend against the same API** and demote Streamlit to internal admin. No business logic lives in Streamlit pages; pages call services. That rule is what makes the ramp cheap.

**Rejected for MVP:** Django (batteries we don't need, heavier ops), Flask+hand-rolled JS (more code than Streamlit for worse tables), Next.js-first (two languages, build chain, slower to first learner value — right answer later, wrong answer now), Dash (fine library, smaller learner familiarity than Streamlit), Jupyter-as-product (great for lessons, not an app), Electron/desktop (distribution burden, no need).

### 2.3 SQLite → PostgreSQL triggers (any one fires the migration milestone)

Concurrent writers >1 sustained · hosted multi-user API · DB file >2 GB · need for row-level security / per-user data isolation in-DB · point-in-time fundamentals history at scale (millions of rows). Until then SQLite + repository-pattern data access (`lab/store.py` interface, no raw SQL outside it) keeps the door open. **Rejected:** MongoDB (relational time-series + joins fit SQL; document store invites schema drift in data contracts), DuckDB as primary store (excellent analytics engine — keep as optional read-side accelerator for backtests later; weaker concurrent-write story), Timescale/Influx (tick data is out of scope and licensed/paid per Stage 1), Redis (no cache need at this scale; in-process cache suffices), Kafka/Airflow (batch EOD ≠ streaming; cron + idempotent jobs suffice).

### 2.4 Other rejected alternatives

VectorBT/backtesting.py as core engine (adopting one hides the fill/cost semantics the Academy teaches; own engine is 57 lines and inspectable — revisit only for speed at multi-year × multi-market scale, behind the same interface) · Zipline (unmaintained lineage, US-centric) · TA-Lib (C dependency pain; EMA/RSI/ATR are 5 lines each) · yfinance as a *production* price source (unofficial, terms-grey, no delivery data — fundamentals cache only, labelled, §4.3) · paid data APIs in MVP (budget; licensing labels first, spend later only against a named gap) · Kubernetes/microservices (absurd at 1.5 CPU; modular monolith §3) · GraphQL (REST + OpenAPI is enough; fewer moving parts for learners to read).

---

## 3. Repository structure (monorepo)

One repo (name user's choice; created empty by user first per standing rule). Academy content and Lab code share data contracts and fixtures, so they version together; PRD § scope decides what ships when.

```
stock-market-class/
├── README.md                  # what/why, paper-only boundary, one-command reproduce
├── LICENSE                    # code licence (user decision); data NOT covered — see DATA_LICENCE.md
├── DATA_LICENCE.md            # per-source licence basis + redistribution rules (§5.6) — P0
├── Makefile                   # setup / test / reproduce / refresh / export-html / lint
├── pyproject.toml             # pinned deps, tool config (ruff, pytest when adopted)
├── requirements.txt           # exact pins for VM venv path (generated, committed)
├── Dockerfile                 # python:3.12-slim, non-root, healthcheck
├── docker-compose.yml         # app (+ postgres profile, off by default)
├── .github/workflows/         # ci.yml (test+lint+gates), data-refresh.yml (optional, §8.1)
├── docs/
│   ├── STAGE1..STAGE6_*.md    # this doc + predecessors (moved, history preserved)
│   ├── PRD.md                 # sibling deliverable, linked not duplicated
│   ├── runbooks/              # §10.1 runbooks as standalone files
│   └── adr/                   # architecture decision records (stack, sqlite, streamlit exit)
├── academy/
│   ├── curriculum/            # Stage 3 lessons as Markdown (source of truth, renders anywhere)
│   ├── prompts/               # versioned prompt library (§5.4) with eval fixtures
│   └── assessments/           # quizzes, rubrics, planted-error exams, answer keys (keys access-gated)
├── lab/                       # ← existing lab/, migrated as-is then refactored behind interfaces
│   ├── contracts/             # data_contracts.py → schema defs + validators per source
│   ├── ingest/                # one module per source (§4): nse_bhavcopy, amfi_nav,
│   │                          #   screener_in, yfinance_fundamentals, stooq, edgar
│   ├── store.py               # repository layer (SQLite now, Postgres later) — only SQL lives here
│   ├── screener.py            # ★/cap/extreme + percentile ranks + reason codes (Project 2)
│   ├── fundamentals.py        # quality engine, missing=neutral, sector templates (Project 3)
│   ├── backtest.py            # D→D+1 engine, India+USA cost models (Project 4)
│   ├── validation.py          # leakage/OOS/walk-forward/shuffle + trial log (§6.3)
│   ├── montecarlo.py          # sequence bootstrap + sizing tables
│   ├── paper.py               # virtual account, kill-switch, audit — NO broker imports, ever
│   ├── research/              # prereg registry, evidence ledger, experiment runners
│   ├── pine/                  # generated .pine export pack + replication notes
│   └── tests/                 # existing 12 + growth per §7; fixtures/ incl. Dec-24 ★28
├── api/                       # FastAPI app: routers/, schemas/ (Pydantic), auth/, errors.py
├── app/                       # Streamlit pages (thin: call api/services only, no logic)
├── exports/                   # static HTML builder (Top1 pattern) + generated snapshots (gitignored)
├── data/
│   ├── raw/                   # immutable source files, content-hashed (gitignored; manifest committed)
│   ├── snapshots/             # frozen reproduction inputs (small, committed: Dec-24 fixture)
│   └── manifest.json          # every raw file: source, fetched_at, sha256, licence label, rows
└── scripts/                   # refresh_daily.py, backfill.py, verify_fixtures.py, backup.py
```

### 3.1 Migration map — what moves, what stays

| Existing asset | Disposition |
|---|---|
| `stock-market-class/lab/*.py` + tests | **Migrate as-is** into `lab/` (history via `git mv` equivalent on first commit); refactor only behind tests (§10 M1) |
| `lab/data_history/` (42 files) + tracker `nse_delivery_cache/` (20 files) | Move to `data/raw/nse_bhavcopy/` with manifest entries; **raw files gitignored** (licence + size), manifest + hashes committed so reproduction can verify or refetch |
| `indian-market-tracker/build_tracker.py`, `accumulation.py`, `patterns.py` | **Stay running** (cron + dashboard depend on them). Extract shared logic (★, Darvas, patterns) into `lab/` modules with tests; tracker becomes a consumer or is retired only after parity fixture passes. No big-bang rewrite |
| `fundamentals_cache.json`, `screener_sectorwise_cache.json`, `universe_nifty500.csv` | Migrate as dated snapshots into `data/snapshots/` + store tables; refresh jobs (§4) replace manual cache files |
| Top 1% Screener Space + `Top1_Screener.html` | **Stay live** as the public snapshot surface; `exports/` builder eventually generates the HTML from the same store so numbers can't drift between Space/HTML/Lab (Dec 26 JUBLINGREA #1-vs-#7 divergence is the lesson: one scoring code path, or label the difference) |
| Stage docs, skill file | Stage docs → `docs/`; skill stays in `custom-skills/` (agent routing, not product code) |

**Rule:** nothing currently serving the user (tracker cron, Space refresh) is broken to build the new thing. Parity fixtures (§8.5) gate every replacement.

---

## 4. Architecture

```mermaid
flowchart TB
    subgraph Sources["External sources (licence-labelled)"]
        NSE[NSE bhavcopy / UDiFF archives]
        AMFI[AMFI NAVAll.txt]
        SCR[screener.in - robots-respecting, partial]
        YF[yfinance fundamentals - cache only]
        STQ[Stooq EOD - USA]
        EDG[SEC EDGAR XBRL - USA]
    end
    subgraph ETL["ETL (batch, idempotent)"]
        ING[ingest/* per-source fetchers<br/>polite rate, retry, 403/429 = stop]
        VAL[contracts validators<br/>schema, bad-row count, holiday-duplicate guard]
        MAN[manifest + content hash<br/>raw store immutable]
    end
    subgraph Core["Lab core (modular monolith)"]
        STORE[(SQLite → PostgreSQL<br/>store.py repository)]
        SCREEN[screener ★/ranks/reason codes]
        FUND[fundamentals quality engine]
        BT[backtest D→D+1 + cost models]
        VALID[validation + prereg/trial log]
        PAPER[paper account + kill-switch<br/>NO live-order surface]
        AI[research assistant<br/>cited, evidence ledger]
    end
    subgraph Serve["Serving"]
        API[FastAPI /api/v1]
        UI[Streamlit Lab UI]
        EXP[Static HTML export]
        PINE[Pine Script export pack]
        ACAD[Academy lessons - Markdown]
    end
    Sources --> ING --> VAL --> MAN --> STORE
    STORE --> SCREEN & FUND & BT & PAPER
    BT --> VALID
    SCREEN --> VALID
    AI --> STORE
    Core --> API --> UI
    STORE --> EXP
    BT --> PINE
    ACAD -. lessons reference lab artefacts .-> Core
```

### 4.1 Module boundaries (enforced, not aspirational)

- `ingest/*` knows source quirks; nothing downstream knows a URL or a source column name. Output = contract rows (§5.7) or a typed failure.
- `store.py` is the only module containing SQL. Services receive/return dataclasses/dicts.
- `screener/fundamentals/backtest/validation/montecarlo/paper` are pure compute over panel/store inputs — no network, no filesystem except audit append in `paper.py`. This is already true of the existing lab; keep it.
- `api/` validates, authorises, serialises; contains no strategy logic. `app/` (Streamlit) contains no logic at all beyond layout — it calls the API or service layer.
- `paper.py` imports nothing network-capable. CI asserts its import graph (§7.7).
- Academy content references lab artefacts by path + fixture ID, never by copying numbers into prose without as-of date.

### 4.2 Data model (core tables, SQLite DDL sketch)

```sql
instruments(symbol, market, name, sector, isin_or_cik, listed_from, listed_to)
universe_membership(universe, symbol, valid_from, valid_to, source)   -- survivorship handling
prices_eod(market, symbol, date, open, high, low, close, volume,
           deliv_qty, deliv_per, adj_factor, source, fetched_at,
           PRIMARY KEY(market, symbol, date))                          -- deliv_* NULL for USA
fundamentals(symbol, market, period_end, filed_at, as_of, metrics_json,
             source, coverage_flags)                                   -- point-in-time: filed_at gates use
mf_nav(scheme_code, date, nav, source)
index_levels(index_code, date, close, source)
screen_runs(run_id, as_of, universe, config_json, config_hash, coverage_json, created_at)
screen_results(run_id, symbol, score, rank, star, extreme, reasons_json)
experiments(exp_id, prereg_hash, hypothesis, config_json, trial_index, status, created_at)
backtest_runs(run_id, exp_id, data_snapshot_hash, code_version, metrics_json, limitations)
paper_accounts(account_id, owner, capital, limits_json, created_at)
paper_orders(order_id, account_id, symbol, side, qty, fill_price, fees, ts, audit_seq)
audit_log(seq, ts, actor, event, payload_json, prev_hash, hash)         -- hash-chained, append-only
evidence_ledger(claim_id, claim, source_url, accessed_at, evidence, confidence, status)
trial_log(trial_id, exp_id, variant_desc, touched_test_data, ts)       -- multiple-testing counter
ingest_runs(run_id, source, started_at, finished_at, status, files, rows, bad_rows,
            duplicates_skipped, coverage_json, error)
```

Notes: `metrics_json` for fundamentals is deliberate (India/USA/sector templates differ; schema-on-read with contract validation at ingest). Prices are long-format; corporate-action `adj_factor` defaults 1.0 with an explicit `adjustment_status` label until a corporate-actions source is wired — unadjusted is labelled, never silently treated as adjusted.

---

## 5. ETL pipelines

Batch EOD only. No streaming, no intraday, no tick data (licensed/paid, Stage 1 §A). Every pipeline: **fetch → hash → validate → load → coverage report**, idempotent, resumable, polite.

### 5.1 Sources

| Source | Data | Method | Cadence | Licence / honesty label |
|---|---|---|---|---|
| NSE Full Bhavcopy (`sec_bhavdata_full_DDMMYYYY.csv`, nsearchives) | EQ OHLC, volume, **delivery qty/%** | Sequential HTTPS, ≥1 s between requests (Stage 5 precedent: 42 files polite fetch), cache-first | Weekday ~19:00 IST (after close, matches Space refresh) | Official archive; redistribution licensed, scraping prohibited in NSE terms (Stage 1 §A) → **personal/research use, raw files not redistributed, derived screens labelled**. Legal review gate before any public/commercial redistribution |
| NSE CM-UDiFF Common Bhavcopy Final | OHLCV (legacy CM CSV discontinued 8 Jul 2024, Stage 1 §A) | Same pattern; parser behind contract so format switch is one module | Weekday | Same as above. Build UDiFF parser early — full-bhavcopy is the delivery source today, UDiFF is the stated successor format |
| NSE F&O bhavcopy + `ind_close_all` | OI/PCR/max-pain inputs, index closes (55 indices in Space) | Same | Weekday | Same; F&O tab labelled paper/educational |
| AMFI `NAVAll.txt` | MF NAVs (14,561 schemes / 56 AMCs / 104 categories in existing tab) | Single file download, parse fixed format | Daily evening IST | Public AMFI file; NAV date shown per scheme (stale schemes exist — label, don't hide) |
| screener.in sector compare + ROCE-40 screen | Sector fundamentals (CMP/P/E/mcap/ROCE/PEG…), screen rows | **Robots-respecting**: check robots.txt, honour disallow, ≥2 s delay, no pagination past robots block, cache weekly | Weekly | **Partial by design**: top ~25/sector published, pagination robots-blocked (Dec 26 finding: Space Finance 25 of 516). Standing user permission to use as source ≠ site permission to scrape — extraction stays robots-respecting, blocked/partial labelled, never filled in. Profile pages login-gated → link only |
| yfinance fundamentals | ROE/D/E/margin/growth/mcap/targets/earnings dates | Weekly batch, cached JSON → store snapshot with `fetched_at` | Weekly | Unofficial source; **cache-only, as-of labelled, coverage % published** (earnings 51% — no flag ≠ no results). Never a price source of record |
| Stooq EOD (USA) | OHLCV daily files | Bulk zip / per-symbol, polite | Weekday US evening | Free with attribution per Stooq terms — verify current terms at build; no delivery concept → `deliv_*` NULL, ★-equivalent uses labelled substitutes (Stage 4 §2.6) |
| SEC EDGAR (USA) | 10-K/10-Q XBRL fundamentals, filing dates | EDGAR APIs with declared User-Agent, ≤10 req/s SEC fair-access (use ≤2/s) | Weekly + on-demand per ticker | Public-domain filings; `filed_at` is the point-in-time gate. Primary source — preferred over aggregators |

### 5.2 Idempotency + holiday-duplicate guard (proven, formalise)

- Raw files are **immutable and content-addressed**: `data/raw/<source>/<file>` + sha256 in manifest. Re-fetch of an existing hash = no-op.
- **Holiday-duplicate guard** (existing `data_contracts.load_panel`, MD5): byte-identical file under a new date = holiday placeholder → skip, record in `ingest_runs.duplicates_skipped`, keep earliest date only. Proven: Dec 25 2026 + 4 Oct–Nov holidays skipped correctly. Upgrade MD5→sha256 in migration; keep semantics identical, fixture-tested.
- Loads are upserts on natural keys (`prices_eod` PK above); re-running any day's pipeline yields identical store state (test §8.3).
- Row-date vs file-date mismatch = bad row (existing behaviour), counted, never silently coerced.
- Partial failure: pipeline loads what validated, marks run `partial`, coverage report states exactly what's missing. **Never** backfill missing values from another source without a labelled substitution record.

### 5.3 Scheduling

Existing pattern continues: Muse scheduled jobs / cron, weekday evenings IST for India EOD (19:00 IST Space precedent), US jobs after US close, weekly fundamentals/sectorwise. Jobs must tolerate: VM restart (state on disk, next run catches up missing sessions by date-diff against store), NSE holidays (guard + no-file = quiet no-op, not an error — tracker precedent: silent on holidays), source downtime (retry with backoff §5.4, then stale-labelled). Every run writes `ingest_runs` + a one-line status the UI surfaces ("Data as of 24 Dec 2026 · coverage 496/500 · 1 duplicate skipped").

### 5.4 Source failure behaviour

403/429 = **hard stop for that source that day** (no retry storm, no UA rotation, no circumvention). Log, label stale, alert (§7.4), human decides. This mirrors the connector rate-limit discipline and robots compliance. Transient 5xx/network: exponential backoff, max 3 attempts, ≥60 s apart. Schema change (missing column): fail the run loudly (existing `ValueError` behaviour), load nothing from that file, alert — silent column-dropping is how delivery data quietly becomes zeros.

### 5.5 Point-in-time + survivorship (engineering controls)

- `prices_eod.date` = session date; decision logic may only read rows with `date <= signal_date`, execution at D+1 (backtest engine already enforces; leakage test §8.4 guards regressions).
- Fundamentals usable only when `filed_at <= signal_date` (EDGAR) or snapshot `as_of <= signal_date` (yfinance/screener.in). Until snapshot history accumulates, fundamental-gated backtests remain **blocked/labelled** (Exp 6 precedent) — the store accumulating weekly snapshots is what unblocks them, honestly, over time.
- `universe_membership` with `valid_from/valid_to`: MVP seeds today's Nifty 500 / S&P 500 with `valid_from = seed_date` and every historical run carries `survivorship: biased (today's universe)` in its limitations until membership history is sourced. Backfilling membership from index-provider archives is a named later milestone, not an assumption.
- Corporate actions: until an adjustment source is wired, `adj_factor=1`, `adjustment_status=unadjusted` on every price-derived output; split/bonus days will show as price jumps — screener/backtest must flag >25% single-day moves as `possible_corporate_action` rather than signal (cheap guard, honest label).

### 5.6 Coverage + licensing labels (P0)

Every dataset, screen run, export and API response carries: `source`, `as_of`, `coverage` (n/N + %), `licence_label`, `partial: bool + reason`, `survivorship`, `adjustment_status`. UI renders these as visible badges (Top1 precedent: partial EQSIS table labelled, CORS-block labelled). `DATA_LICENCE.md` records per-source basis and the redistribution rule: **raw exchange files never leave the repo/host; derived analytics labelled; commercial/public redistribution requires licence review first** (NSE EOD tariff ₹1,00,000 p.a. class, Stage 1 §A — budget line in §9.5, not MVP spend).

### 5.7 Data contracts

Per-source contract = required columns, types, ranges, null policy, uniqueness, freshness SLA. Existing `REQUIRED` list in `data_contracts.py` is the seed. Contracts versioned (`contract_version` in manifest); breaking source change = new contract version + migration note, old snapshots still reproducible. Validation outcomes: `bad_rows` count + samples logged; run fails if bad_rows >1% or any required column missing; coverage below source-specific floor (e.g. bhavcopy symbols <90% of universe) = `partial` + alert, not silent success.

---

## 6. Data validation, quality gates & AI integration

### 6.1 Quality gates (pipeline-level, blocking where stated)

| Gate | Rule | Blocking? |
|---|---|---|
| Schema | Required columns present, types parse | Yes — load nothing |
| Duplicate/holiday | Content hash seen → skip + record | No — expected on holidays |
| Bad rows | ≤1% tolerated, counted + sampled | >1% blocks |
| Coverage floor | Symbols present vs universe (bhavcopy baseline 496/500 = 99.2%) | Below floor → partial + alert |
| Freshness | Latest session = last trading day (holiday-aware) | Stale >1 session → banner + alert |
| Range sanity | close>0, volume≥0, 0≤deliv_per≤100, deliv_qty≤volume (flag violations) | Row-level reject |
| Cross-source spot check | Weekly: 20 symbols bhavcopy close vs tracker/Space values | Mismatch → investigate before publish |
| Reproduction fixture | Dec-24 ★28/extreme-4 exact (§8.5) | Yes — release gate |

### 6.2 AI research assistant (cited, bounded)

Scope: company briefs from supplied filings, ratio extraction with page citations, thesis/anti-thesis drafts, code explanation, prompt-library exercises (Academy M1). **Not** a signal generator, not a price predictor, no buy/sell verdicts — output schema has no field for them.

Controls (Stage 1 §A: vendor-warned hallucinated citations):
- Every numeric claim must carry `source_doc + page/section` or be marked `unverified`; UI renders unverified claims visually distinct.
- Extracted numbers are **recomputed** where structured data exists (EDGAR XBRL / store fundamentals); mismatch > tolerance → claim flagged, both values shown.
- Assistant reads only documents/data the user supplies or the store holds; no silent web fetching in MVP (web research, if added, goes through the evidence-ledger flow with accessed-at stamps).
- All assistant outputs that enter course/lab artefacts pass human sign-off; the planted-error exam (Stage 2 M1) is the learner-facing version of this gate.
- **No fabricated data rule, enforced in schema:** assistant responses are structured (Pydantic) with `value | null + reason` per field; `null` renders as "not in source", never interpolated. Prompt templates include the explicit unknown-if-absent instruction (Stage 2 pattern).

### 6.3 Evidence ledger + preregistration + trial log (P0)

- `evidence_ledger` table = Stage 1 ledger as data: claim | source | accessed | evidence | confidence | status (verified/advertised/third-party/inference/unknown). Academy/lab claims link to ledger IDs.
- **Preregistration flow:** create experiment → write hypothesis, frozen rules, universe, window, primary metric, decision rule → system computes sha256 over canonical text+config, timestamps, locks record (append-only; edits create a new version, old hash retained) → only then may confirmatory runs reference it. Stage 5 `PREREG_delivery30` is the worked example and first migrated record.
- **Trial log:** every variant/threshold/parameter set evaluated against any data increments `trial_log` with `touched_test_data` flag. Reports must disclose trial count; validation module computes the multiple-testing hurdle note (Bailey–López de Prado intuition, Stage 5 V3). Discovery vs confirmatory samples are distinct record types; confirmatory stats exclude discovery windows by construction (query-level, not honour system).
- Audit hash-chain (§7.6) covers prereg locks, trial entries, paper orders, ingest runs.

### 6.4 Prompt library + provider abstraction + cost controls

- Prompts versioned in `academy/prompts/` (git), each with: purpose, input schema, output schema, model notes, eval fixture (planted-error cases), version. Prompt change = PR + eval run.
- Provider abstraction: single `ai/client.py` interface (`complete(messages, schema, max_tokens) -> structured`), adapters per provider, model ID + provider recorded on every output for reproducibility. Free tiers first; no provider lock-in in prompts (plain instructions + JSON schema).
- Cost controls: per-user daily token cap, per-request `max_tokens`, response caching keyed by (prompt version, input hash), cheapest-model default with explicit upgrade action, monthly spend ceiling with hard stop (MVP ceiling ₹0 — free tier only; raising it is a user decision recorded in config). Token usage logged to `audit_log` aggregates; dashboard shows spend vs cap. OmniRoute/FreeLLMAPI exist on this VM for the user's external tools — the product does **not** depend on them (servers don't survive restart; product must run clean elsewhere).

---

## 7. Auth, API, errors, logging, audit

### 7.1 AuthN/AuthZ — MVP single-user → multi-user path

**MVP (Lab-first, single user = owner):** no public signup. Streamlit/API behind a single shared secret / basic-auth at the reverse-proxy or Streamlit secrets level; API requires `Authorization: Bearer <token>` from env; token never in repo. Local VM run binds localhost only. This is honest MVP auth — labelled as such, not dressed up.

**Multi-user path (when PRD § says public):** OIDC via a free-tier identity provider (e.g. Google OAuth / Clerk / Supabase Auth class — verify free quotas at adoption) → JWT verified in FastAPI dependency → `owner` column scoping on paper accounts, experiments, journals (already in schema §4.2) → roles: `learner` (own data), `instructor` (course content, aggregate stats), `admin` (ingest, user management). Row-level checks in service layer + tests (§8.6); Postgres RLS as defence-in-depth after migration. Answer keys / assessment solutions are instructor-role only — never shipped in learner payloads.

**Never:** broker credentials, bank details, PAN/Aadhaar, or payment data in MVP. If payments arrive later, hosted checkout only (no card data touches this codebase).

### 7.2 API contracts

REST, JSON, `/api/v1` prefix, OpenAPI generated from Pydantic schemas (FastAPI). Versioning: additive changes within v1; breaking change = `/api/v2` with v1 maintained until UI migrates. All list endpoints paginate (`limit`≤200, `offset`, `total`). All responses carry the §5.6 label block where data-derived.

| Endpoint | Purpose | Notes |
|---|---|---|
| `GET /health` | Liveness + version + store status | No auth; no data leakage |
| `GET /api/v1/meta/freshness` | Per-source as-of, coverage, stale flags | Powers UI banners |
| `GET /api/v1/screen?market=IN&as_of=&universe=nifty500` | Ranked screen with ★/extreme/reasons | `config_hash` in response; CSV via `Accept: text/csv` |
| `GET /api/v1/instruments/{symbol}` | Profile, fundamentals (as-of), price history | Coverage flags per metric |
| `POST /api/v1/experiments` | Create experiment (draft) | Returns id |
| `POST /api/v1/experiments/{id}/preregister` | Lock hypothesis+rules → sha256 | Immutable; 409 if already locked |
| `POST /api/v1/backtests` | Run backtest from config | Async job pattern below; returns `run_id` |
| `GET /api/v1/backtests/{run_id}` | Status, metrics, limitations, trial count | Limitations field mandatory, non-empty |
| `GET /api/v1/paper/accounts/{id}` | Equity, positions, limits, halted state | Owner-scoped |
| `POST /api/v1/paper/accounts/{id}/orders` | **Paper** order (virtual fill at supplied/latest EOD price + slippage + costs) | Risk rejects → 422 with reason code; audit-logged |
| `POST /api/v1/paper/accounts/{id}/kill-switch` | Manual halt / resume (resume requires explicit confirm) | Audit-logged; drill endpoint for Academy |
| `GET /api/v1/evidence?status=verified` | Evidence ledger query | Citations for UI/assistant |
| `POST /api/v1/assistant/brief` | Cited brief from supplied doc/store data | Structured schema §6.2; token-capped |
| `GET /api/v1/exports/pine/{strategy}` | Pine Script pack download | Text; includes property sheet (costs/slippage) |

Long jobs (backtest, ingest): `202 Accepted` + poll `GET .../{run_id}`; job state in store (survives restart; orphaned `running` jobs marked `interrupted` on boot). No websockets in MVP.

**Error format (uniform):**
```json
{"error": {"code": "RISK_REJECT_MAX_POSITIONS", "message": "…human readable…",
           "details": {}, "request_id": "…"}}
```
Codes are stable enums (`VALIDATION`, `NOT_FOUND`, `CONFLICT_PREREG_LOCKED`, `RISK_REJECT_*`, `SOURCE_STALE`, `RATE_LIMITED`, `INTERNAL`). 4xx = caller fault with actionable message; 5xx = bug, generic message + request_id, details in logs only. Risk rejects are 422, never 500 — they are the system working.

### 7.3 Error handling principles

Fail loud at boundaries (ingest schema, prereg lock, risk limits), degrade labelled in the middle (partial coverage, stale source → banner, not crash), never fabricate to fill a gap. Exceptions in compute modules propagate typed errors; API layer maps to codes; Streamlit renders the message + request_id. No bare `except: pass` anywhere — lint-enforced.

### 7.4 Logging / monitoring / alerting

- Structured JSON logs (stdlib `logging` + formatter): `ts, level, component, event, request_id/run_id, duration_ms, rows, coverage`. No secrets, no PII, no raw source payloads in logs.
- Metrics that matter (dashboard + weekly summary): ingest success/partial/fail per source, freshness lag sessions, coverage %, screen ★ count vs fixture expectation, backtest job duration, paper kill-switch activations, AI tokens/spend vs cap, API 5xx rate.
- Alerting MVP: scheduled-job failure or stale>1 session or fixture failure → message to owner via existing Muse channel/cron report (tracker precedent: report only on material change). Hosted later: uptime check (free tier) + log-based alerts. No PagerDuty theatre at this scale.
- Health endpoint + boot self-check: store opens, manifest verifies, fixture quick-check (★ count on snapshot) — failure = refuse to serve stale-as-fresh; serve with banner instead.

### 7.5 Audit logs

Append-only `audit_log` with hash chain (`hash = sha256(prev_hash + canonical_payload)`), covering: ingest runs, prereg locks, trial entries, backtest runs (config+data snapshot hash+code version), paper orders/kill-switch, assistant calls (model, prompt version, tokens), auth events, exports. Paper JSONL audit (existing) migrates into this table; JSONL export retained for learner inspection (30-session evidence format, Stage 5 §6). Tamper-evidence, not tamper-proofing — stated honestly. Retention: indefinite for prereg/trial/paper (they are the scientific record); operational logs 90 days.

---

## 8. Testing strategy

Existing: 12/12 unittest pass (star/no-star/extreme, costs, missing=neutral, panel dedupe, leakage, no-same-bar-fill, paper P&L/audit, risk limits, kill-switch, MC negative-edge). Strategy = keep every one, grow by layer. **Coverage targets:** compute core (`screener/fundamentals/backtest/validation/paper/montecarlo`) ≥90% line; ingest contracts ≥85%; API ≥80%; UI smoke only. Coverage is a floor, not the goal — fixture and property tests below matter more.

### 8.1 Unit
Pure-function tests per module (existing pattern). New: percentile ranks/tie handling, USA cost model, corporate-action flag, prereg hash canonicalisation, trial counter increments, token-cap enforcement, Pine export golden files.

### 8.2 Integration
Ingest→store→screen→API round-trip on snapshot data; paper account lifecycle (init→buy→kill-switch→resume→sell→audit chain verifies); assistant schema validation with stubbed provider (no live LLM in CI).

### 8.3 Data-quality
Contract tests per source with recorded sample files (including a holiday-duplicate pair, a schema-broken file, bad-row samples); idempotency test (run pipeline twice → identical store hash); coverage-floor behaviour; freshness/holiday calendar logic.

### 8.4 Backtest-validation + leakage (the scientific core)
- Leakage truncation test on **every** signal function (existing `leakage_check`, generalised): delete future rows → signals at D unchanged.
- No-same-bar-fill test per strategy type; cost-model tests (India round-trip 0.323% at 5 bps/side slippage pinned; USA model pinned separately).
- Point-in-time join test: fundamentals filed after signal date must not affect screen/backtest (synthetic two-snapshot fixture).
- Survivorship label test: run on today's universe over past window → limitations contain survivorship warning (assert string, so it can't be dropped silently).
- Shuffle/permutation/bootstrap determinism: fixed seeds, pinned expected outputs within tolerance.
- Trial-log test: evaluating N variants increments counter by N; confirmatory run excludes discovery window.

### 8.5 Regression / reproduction fixtures (release-blocking)
| Fixture | Expected |
|---|---|
| Dec 24, 2026 screen (snapshot inputs) | **★28, extreme 4**, top-5 order pinned |
| Stage 5 delivery≥30 confirmatory run | base −0.21%, gated +0.01%, diff +0.22%, perm p=0.014 (seed-pinned) |
| Paper demo replay (20 Nov signal) | equity ₹10,13,278, 40 orders |
| Holiday guard | Dec 25 + Oct/Nov duplicates skipped, session count exact |
| Fundamentals coverage | margin/growth 99.4 / ROE 96 / D/E 92 / earnings 51.4 (snapshot) |

Fixture inputs committed under `data/snapshots/` (small, licence-checked: derived/minimal rows for test purposes; raw exchange files stay gitignored with manifest hashes — if licence review says even fixture rows can't be committed, fixtures become hash-verified local files and CI uses synthetic equivalents; decision recorded in `DATA_LICENCE.md`).

### 8.6 Security tests
Auth required on all `/api/v1` (except health); owner-scoping (user A cannot read user B paper account — IDOR test); token not in logs; dependency scan clean (§9.4); **paper-only gate:** CI grep asserts no broker SDK imports, no order-placement URLs, `paper.py` import graph has no network modules; secrets scan on repo.

### 8.7 Performance
Budgets on VM-class hardware (1.5 CPU): daily ingest <5 min; screen over 500 symbols <2 s; 1-year × 500-symbol backtest <60 s; API p95 <500 ms for cached reads; Streamlit first paint <3 s on snapshot data. Perf test = timed fixture runs in CI with generous thresholds (catch 10× regressions, not noise). Monte Carlo 2,000 trials on ~650 trades already runs acceptably in stdlib — keep trial counts configurable, default modest.

### 8.8 UAT / paper validation
Learner UAT scripts tied to Academy gates: reproduce Dec-24 screen from UI; run prereg→backtest→report flow; kill-switch drill; stale-data banner hunt (Stage 5 dashboard assessment). **30+ paper sessions** logged before any strategy is described as paper-validated (release gate §10.2) — sessions counted from audit log, not self-report.

---

## 9. CI/CD, deployment, security, costs

### 9.1 CI/CD

GitHub Actions (free tier; verify minutes/quota at setup): on PR/push → lint (ruff) → unit+integration+data-quality+leakage tests → reproduction fixtures → security gates (grep paper-only, secrets scan, dependency audit) → build Docker image. Merge to `main` only green. CD MVP = manual deploy (one command / one click) — auto-deploy to a public host only after auth + licence labels are verified in staging. Data-refresh workflow in Actions is *optional* (cron on VM / Muse schedule is the incumbent); if used, it must respect source politeness and never commit raw exchange files.

### 9.2 Deployment — free-first options + this-VM reality

| Option | Cost | Fit | Caveats (verify at signup — free tiers change) |
|---|---|---|---|
| **This VM (incumbent)** | ₹0 marginal | Dev + scheduled batch + personal Lab | 1.5 CPU/~6 GB, memory pressure observed, **servers don't survive restart** — run batch + on-demand UI, not 24×7 public service; sticky-bit/restart fragility is documented history |
| Streamlit Community Cloud / HF Spaces class | ₹0 tier | Public Lab demo UI | Sleep/cold-start, resource caps, public-repo requirements may apply; data licence labels must be right before anything public |
| Fly.io / Render / Railway class (small container) | ₹0–~₹500/mo class | API + UI always-on | Free tiers shrink often; sleep policies; egress limits. Budget-capped choice only |
| VPS (Hetzner/Contabo class, 2 vCPU/4 GB) | ~₹400–900/mo class | First real production home: Docker compose, cron, Postgres | First spend beyond ₹1,000 only with user approval; still cheap vs data licences |
| Static export (existing Top1 HTML pattern) | ₹0 | Shareable snapshots, Academy handouts | CORS-blocked live update (labelled); snapshot staleness labelled |

**MVP deployment = VM batch + local Streamlit + static export** (all proven patterns). Public hosting is a PRD § decision gated on auth (§7.1) + licence review (§5.6). Environments: `dev` (VM, snapshot data), `staging` (hosted, real EOD, owner-only auth), `prod` (public, only when gates pass). Config via env vars; `.env` never committed; per-env data stores fully separate.

### 9.3 Backup / recovery

Nightly: SQLite file copy + manifest + audit export → dated archive (VM disk + one off-VM copy: user's Drive/GitHub private artefact class — raw exchange files excluded per licence, store/manifest included). Weekly: verify restore into scratch dir + fixture run. RPO 24 h (EOD data refetchable from archives; prereg/trial/paper records are the irreplaceable part — audit log also appended to a second location on write when hosted). RTO: restore = copy file + start app (<30 min target, drilled §10.1).

### 9.4 Security controls

Secrets in env/secret manager only; rotation on suspicion; least-privilege tokens. Dependencies pinned + `pip-audit` (or equivalent) in CI; update monthly or on CVE. API rate limits (per-token, e.g. 120 req/min reads, 10/min compute/assistant) + request size caps. Input validation via Pydantic everywhere; parameterised SQL only (store layer). HTTPS at host/proxy; security headers; CORS allowlist (no `*` on authenticated API). Robots compliance + polite rates in ingest (§5.1/5.4) treated as a security/compliance control, not etiquette. No PII/broker/payment data in MVP (§7.1) — smallest attack surface is the one we refuse to build. Educational-advice boundary in UI copy: paper/educational labels, no personalised recommendations, no return promises (Stage 1/3 discipline).

### 9.5 Cost estimates (₹, honest ranges — verify prices/quotas at purchase; free tiers change)

| Item | MVP (Lab-first) | First public / scale | Notes |
|---|---|---|---|
| Compute/hosting | **₹0** (VM + static export) | ₹400–900/mo VPS class | Only on PRD § public decision |
| Database | ₹0 (SQLite) | ₹0 (Postgres on same VPS) | Managed DB only at real scale |
| Domain | ₹0 (subdomain/host URL) | ~₹800–1,200/yr | Optional branding |
| AI assistant | **₹0** (free tiers, capped) | Usage-based, hard ceiling set by user | Token caps §6.4; never uncapped |
| Market data | ₹0 (archives/AMFI/EDGAR/Stooq, labelled partial) | NSE licence class ₹1,00,000 p.a. EOD (Stage 1 tariff) **only if** redistribution/commercial use requires it | Largest future cost; legal review decides, not engineering |
| CI/monitoring | ₹0 free tiers | ₹0–500/mo | Verify quotas |
| **Total** | **₹0–1,000 initial ✓** | ~₹500–1,500/mo + licence if triggered | Within confirmed free-first direction |

---

## 10. Runbooks, release gates, Stage 7 milestone plan

### 10.1 Operational runbooks (each: detect → act → verify → record)

1. **Daily refresh failure:** check `ingest_runs` + job log → classify (holiday no-file = quiet OK; network/5xx = rerun once after backoff; schema = stop, inspect file header vs contract, do not force-load) → rerun `scripts/refresh_daily.py --date <d>` (idempotent) → verify freshness endpoint + ★ count sanity vs prior session → record in run log. UI shows stale banner throughout; never backdate as-of.
2. **Duplicate bhavcopy (holiday placeholder):** guard auto-skips + records → verify session calendar excludes the date → no action; if guard *fails* to skip (hash differs but rows identical), quarantine file, compare row-level, add fixture, fix guard before next refresh.
3. **Source blocked 403/429:** hard stop that source for the day (§5.4) → label stale/partial in UI → check robots/terms for change → resume next day at polite rate; repeated blocks = source redesign or drop, never circumvention (no UA rotation, no proxy evasion).
4. **Stale fundamentals:** weekly job missed/failed → coverage + as-of banner ages visibly → rerun weekly batch; if yfinance/screener.in shape changed, contract test fails loudly → fix parser against recorded sample → backfill snapshot (new as-of; never overwrite old snapshot — point-in-time history is the asset).
5. **Paper kill-switch activation:** automatic on daily-loss limit (existing code) or manual endpoint → verify halted state + audit entry → review positions/prices that triggered → resume only by explicit owner action with reason recorded → Academy drill version runs on a sandbox account quarterly.
6. **Restore from backup:** stop app → copy latest verified archive → boot self-check (§7.4) → reproduction fixture → freshness check + catch-up ingest for missing sessions → record incident + data-loss window (expect ≤24 h EOD, refetchable; prereg/paper loss = escalate immediately).
7. **Fixture/reproduction failure after deploy:** treat as release-blocking defect → roll back to previous image/commit → diff config/data snapshot hashes → fix forward only with new fixture evidence. Numbers changing silently is the one unforgivable bug class here.

### 10.2 Release gates checklist (all must pass; from SKILL.md + Stage 5)

- [ ] Reproduction fixtures exact (★28/extreme-4; Stage 5 diff; paper replay)
- [ ] 100% of published backtests reproducible one-command from frozen inputs; costs included; leakage tests pass
- [ ] Prereg + trial log active; every confirmatory claim links a prereg hash; trial counts disclosed
- [ ] Data labels complete: source/as-of/coverage/licence/partial/survivorship on every screen/export/API response
- [ ] Paper-only gate: no broker imports/endpoints/credentials in codebase or dependencies (CI grep green)
- [ ] Citations 100% on assistant/course numeric claims or marked unverified
- [ ] Auth on all non-health endpoints; owner-scoping tests pass; secrets scan + dependency audit clean
- [ ] Backup taken + restore drilled within last 30 days
- [ ] 30+ paper sessions logged before any "paper-validated" language (per strategy)
- [ ] 0 critical defects; known limits documented in release notes (history length, survivorship, coverage gaps)
- [ ] Success metrics reported = reproducibility/coverage/gate pass rates — **no return-based marketing claims**

### 10.3 Stage 7 implementation milestones (ordered, estimable chunks)

Estimates = focused build sessions for one builder+agent pair; each milestone ends green-tests + demoable. Order respects dependencies; Academy content expansion rides alongside from M4 (lessons reference live artefacts).

| # | Milestone | Contents | Done when | Est. |
|---|---|---|---|---|
| M0 | Repo + migration | User creates empty repo; monorepo scaffold (§3); lab migrated as-is; manifest for existing caches; CI with existing 12 tests + fixture ★28 | CI green; `make reproduce` reruns Stage 4/5 numbers | 1–2 |
| M1 | Store + contracts | SQLite schema (§4.2), `store.py`, contract validators, sha256 guard, ingest NSE bhavcopy + AMFI into store; tracker parity check | Idempotency + data-quality tests pass; freshness endpoint data ready | 2–3 |
| M2 | Screener/fundamentals v2 | Percentile ranks (fix 5.0 ties), reason codes, configurable weights, CSV export; fundamentals snapshots accumulate weekly | Dec-24 fixture still exact under v2 config; coverage report in UI data | 2 |
| M3 | API + Streamlit Lab UI | FastAPI `/api/v1` core endpoints, token auth, Streamlit pages (screen, instrument, freshness banners), Plotly charts | UAT script: reproduce screen + read labels end-to-end | 3–4 |
| M4 | Backtest/validation/paper in product | Backtest jobs, prereg lock flow, trial log, Monte Carlo sheets, paper accounts + kill-switch UI, audit hash-chain | Prereg→run→report flow demo; paper drill passes; Stage 5 fixture via API | 3–4 |
| M5 | USA pack | Stooq ingest, EDGAR fundamentals (filed_at gating), USA cost model, schema-diff labels, S&P 500 mini-screen | USA screen labelled (no delivery); point-in-time join test pass | 2–3 |
| M6 | Assistant + evidence ledger | Provider abstraction, prompt library v1 + evals, cited brief endpoint, ledger UI, token caps | Planted-error eval pass rate recorded; spend dashboard ₹0 | 2–3 |
| M7 | Exports + Pine pack | Static HTML from store (single scoring path), Pine export + replication notes | HTML/Streamlit/API numbers identical on same as-of | 1–2 |
| M8 | Hardening + staging | Rate limits, security tests, backup/restore drill, runbooks as files, staging deploy (owner-only) | Release-gate checklist (§10.2) all green on staging | 2 |
| M9 | Academy packaging | Lessons in repo rendered, assessments wired to lab artefacts, gate exams (planted-error, peer-reproduction, 30-session) | One full module completable end-to-end by a test learner | 3+ (content-paced) |

**Explicitly not in Stage 7 MVP:** live orders/broker integration (absent by design), intraday/tick data, public multi-user launch (auth path ready, launch is PRD § + licence decision), payments, mobile app, strategy marketing of any kind. Delivery≥30 gate stays a research finding until 6–12 months multi-regime frozen-rule retest + user decision (Stage 5 §1) — engineering builds the retest harness, not the conclusion.

---

## 11. Risks & open decisions (engineering view)

| Risk / decision | Impact | Mitigation / owner |
|---|---|---|
| NSE data terms vs public/commercial use | Could force licence spend or feature limits | Labels P0 now; legal review before public launch; raw never redistributed |
| Short history (57 sessions) + survivorship universe | Strategy conclusions impossible near-term | Product sells validation discipline, not edge; accumulate history + membership data |
| Fundamentals point-in-time gap | Exp 6-class tests blocked | Weekly snapshots from M1; EDGAR filed_at for USA from M5 |
| Free-tier/host changes, VM restarts | Downtime, lost servers | Batch-first, disk state, static export fallback, Docker portability |
| Streamlit ceiling | UX/multi-user limits | API-first rule + pre-committed Next.js exit ramp (§2.2) |
| AI citation hallucination | Wrong numbers in briefs/lessons | Schema + recomputation + unverified marking + human sign-off (§6.2) |
| Scope creep toward live trading | Regulatory + user-harm risk | Paper-only absence enforced in CI; separate gated decision, not a feature flag |
| Repo name / licence / domain / public-launch timing | Branding/legal | User decisions; engineering defaults recorded in ADRs, reversible |

**Stage 6 → 7 handoff:** PRD § locks scope/priorities; this document locks how it's built. First build action on user go: M0 (user creates empty repo first, per standing rule), then M1. Nothing in Stage 7 starts by breaking the tracker cron or the Top 1% Space — parity fixtures gate every replacement.
