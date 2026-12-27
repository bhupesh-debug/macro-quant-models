# Stage 2 — Curriculum Reverse-Engineering & Knowledge Map
## Stock Market Class / Course REA — placeholder: Stock Market Using AI – SpringPad AI Masterclass
**Date:** 27 Dec 2026 · **Stage:** 2 of 7 · Original material only; advertised vs verified kept separate; Stage 1 sources cited where reused (`STAGE1_Research_Evidence_Ledger_2026-12-27.md`, accessed 27 Dec 2026). Paper/educational only, not financial advice. No proprietary/paid course content reproduced; private workshop contents unknown and never invented.

## 0. How to read this document
Each advertised module is reverse-engineered into the underlying knowledge a professional would actually need: **what / problem / why / prerequisites (finance · math · programming) / tools / data / workflow / formulas / worked example / mistakes / limits / professional implementation / working project / practical exam**. Every module opens with an **Advertised vs Verified** box sourced from Stage 1. The advertised order is a marketing sequence; §10 gives an improved learning sequence with rationale. §9 is the missing validation-science layer — the single biggest gap between the advertisement and a professional quant curriculum.

**Legend:** ✅ verified (Stage 1 primary source) · 📣 advertised-only (seller-stated) · 🔍 inference · ❓ unknown.

---

## 1. Module 1 — Claude AI & Financial Prompt Engineering
> **Advertised vs Verified:** 📣 AI research workflow, templates, bonuses (₹18,924 seller-valued) — agenda only. ✅ Claude/ChatGPT/Gemini/Perplexity have web search + citations + file analysis; ✅ vendors themselves warn citations can hallucinate/be incomplete — check originals; ChatGPT Python sandbox has no external API; Perplexity partially extracts long files; Gemini can miss details on context overflow (Stage 1 §A/§B).

- **What:** Using LLMs as a research assistant — structured prompts that force source-cited, schema-shaped financial analysis (company brief, ratio extraction, earnings summary, thesis/anti-thesis), plus prompt libraries that make the workflow repeatable.
- **Problem it solves:** Research is slow and unstructured; beginners don't know what to ask or how to verify answers.
- **Why professionals use it:** First-draft synthesis, document triage, code generation — never as the source of truth. The professional skill is *verification*, not prompting.
- **Prerequisites:** Finance — statements vocabulary, ratios. Math — percentages, growth rates. Programming — none to start; JSON/CSV literacy helps.
- **Tools:** Claude / ChatGPT / Gemini / Perplexity; spreadsheet; PDF reader. **Data:** annual reports, exchange filings (BSE/NSE announcements), concall transcripts — primary documents, not AI summaries of them.
- **Workflow:** (1) Define question + output schema. (2) Supply primary document. (3) Prompt: extract → compute → cite page/line → flag missing. (4) Independently recompute 2–3 numbers by hand/spreadsheet. (5) Log claim, source, date in evidence ledger. (6) Separate fact vs interpretation in output.
- **Formulas:** none intrinsic; prompt pattern = Role + Task + Source constraint + Schema + Verification step + "say unknown if not in source".
- **Worked example:** Upload annual report → prompt extracts revenue, EBITDA, PAT, CFO, debt with page citations → learner recomputes EBITDA margin and CFO/PAT in a sheet → mismatches become the lesson.
- **Common mistakes:** Treating cited AI answer as proof; asking for buy/sell verdicts; no as-of date; pasting numbers without units (₹ lakh vs crore); accepting ratios without denominator definitions.
- **Limits:** Hallucinated citations ✅; stale training data; file-size/extraction limits ✅; no licensed point-in-time data inside chat tools ❓ (Stage 1 §E).
- **Professional implementation:** Prompt library versioned in git; every output carries source + as-of + confidence; numeric extraction validated against structured data (XBRL/filings); human sign-off gate.
- **Working project:** Cited research assistant: given ticker + filing PDF, produces 1-page brief where every number links to a page and passes a recomputation check.
- **Practical exam:** Given an AI-generated company brief with 3 planted errors (wrong unit, stale year, invented ratio), find and correct all 3 with sources in 30 minutes.

## 2. Module 2 — AI Stock Screening
> **Advertised vs Verified:** 📣 "screen thousands of stocks", backtest "in minutes", patterns/seasonality. ✅ NSE bhavcopy archives are official; legacy CSV discontinued Jul 2024 → UDiFF; voluminous/tick data chargeable, redistribution licensed, scraping prohibited in NSE terms (Stage 1 §A). ❓ No licensed point-in-time, survivorship-free screening data inside the advertised AI tools was established.

- **What:** Filtering/ranking a defined universe (e.g., Nifty 500) by fundamental + technical + liquidity criteria into a watchlist with explicit scores.
- **Problem:** Universe too large to inspect manually; ad-hoc stock tips have no reproducible rule.
- **Why professionals use it:** Screens generate *candidates for research*, not buy signals. Edge, if any, comes from factor definition + validation, not the filter itself.
- **Prerequisites:** Finance — market cap, PE, ROE, debt. Math — percentiles, z-scores, weighted sums. Programming — Python/pandas or spreadsheet filters.
- **Tools:** Python + pandas; screener.in (robots-respecting, partial by design — user's existing asset); exchange bhavcopy. **Data:** OHLCV + delivery (bhavcopy), fundamentals with as-of dates, corporate actions, index membership history.
- **Workflow:** (1) Freeze universe + as-of date. (2) Clean: adjust splits/bonuses, handle missing = neutral/flag, never fabricate. (3) Compute factors. (4) Rank within sector/universe (percentile). (5) Weighted score with published weights. (6) Export candidates + reason codes. (7) Re-run next session; diff lists.
- **Formulas:** Percentile rank; z = (x−μ)/σ (winsorized); score = Σ wᵢ·rankᵢ, Σwᵢ=1; delivery % = delivery qty / traded qty; volume multiple = vol / avg vol (prev 5 sessions — user's ★ definition).
- **Worked example:** User's Top 1% Screener: ★ accumulation (CMP, volume, delivery each above prev-5-session averages) + Darvas + CPR/NCPR + capped multiples + extreme-print flag — a real, inspectable implementation to teach from.
- **Mistakes:** Screening on today's index members for past dates (survivorship); using restated fundamentals as if known then (look-ahead); ranking raw PE across sectors; no liquidity floor; score weights tuned to recent winners.
- **Limits:** Free data is delayed/incomplete; fundamentals coverage gaps (user's cache: earnings dates ~51%); screen output ≠ expected return.
- **Professional implementation:** Point-in-time database, corporate-action adjustment, frozen snapshots per run, reason codes, coverage report, backtest of screen-as-strategy before any claim.
- **Working project:** NSE screener v2: configurable factors/weights, sector-relative ranks, coverage + as-of labels, CSV export with reason codes.
- **Practical exam:** Given two screens of same date with different results, diagnose which used survivorship-biased universe and prove it from membership data.

## 3. Module 3 — AI Financial Statement Analysis (PEAK)
> **Advertised vs Verified:** 📣 PEAK framework "decodes statements, 40+ hrs → 15 min" — no acronym expansion, rules, or comparison found (Stage 1 §B). ❓ PEAK substance unknown; this module therefore teaches statement analysis itself, original material, and treats PEAK as an unverified label.

- **What:** Reading income statement, balance sheet, cash-flow statement as one system; ratio analysis; quality-of-earnings checks; valuation (multiples, DCF, comps).
- **Problem:** Beginners read PAT and PE only; accrual profits can diverge from cash for years.
- **Why professionals use it:** Credit and equity decisions both start with cash conversion, leverage, and return on capital vs cost of capital.
- **Prerequisites:** Finance — accounting identities. Math — ratios, CAGR, discounting. Programming — spreadsheet; Python for extraction.
- **Tools:** Annual reports, XBRL filings, spreadsheet/Python. **Data:** 5–10y statements, segment notes, contingent liabilities, related-party notes.
- **Workflow:** (1) Reconcile three statements. (2) Common-size + trend. (3) Ratios: margins, ROE/ROCE, leverage, interest cover, working-capital days. (4) Cash quality: CFO/PAT, accruals, capex vs depreciation. (5) Red flags: receivables/inventory growing faster than sales, capitalised costs, auditor remarks. (6) Valuation with explicit assumptions + sensitivity. (7) Thesis, anti-thesis, kill criteria.
- **Formulas:** ROE = PAT/avg equity; ROCE = EBIT/(equity+net debt); DuPont ROE = margin × asset turnover × leverage; FCF = CFO − capex; DCF = Σ FCFₜ/(1+r)ᵗ + terminal value; accrual ratio = (PAT−CFO)/avg assets.
- **Worked example:** Two companies, same PAT growth: A converts 95% to CFO, B converts 40% with receivables ballooning — B's "growth" is the lesson.
- **Mistakes:** Annualising one quarter; ignoring one-offs; PE without cycle context; DCF with terminal value >80% of answer and no sensitivity; AI-extracted numbers unchecked (Module 1 exam applies).
- **Limits:** Accounting choices differ; consolidated vs standalone; banks/NBFCs need different ratios (NIM, GNPA, credit cost).
- **Professional implementation:** Quality score with published sub-scores, missing = neutral, sector-specific templates, every input cited to filing page.
- **Working project:** Fundamental engine: statements → ratios → quality score → comps table → DCF sensitivity grid, all inputs sourced.
- **Practical exam:** From a real annual report (unseen), produce ratios + 3 red flags + valuation range with assumptions in 90 minutes; AI allowed, citations mandatory.

## 4. Module 4 — AI Backtesting with Claude
> **Advertised vs Verified:** 📣 Backtest "in minutes" by uploading Excel. ✅ ChatGPT sandbox Python has no external API; AI code must be inspected/run reproducibly (Stage 1 §A). ✅ Bias definitions and multiple-testing false-Sharpe hurdle are established literature (CFA; Bailey & López de Prado, Stage 1 §A).

- **What:** Simulating explicit strategy rules on historical data with costs, producing trade log, equity curve, drawdown, risk-adjusted metrics — and validating out-of-sample.
- **Problem:** "This pattern works" claims are untestable without rules, data, and costs.
- **Why professionals use it:** To *reject* bad ideas cheaply and size risk — a backtest is a falsification tool, not a profit promise.
- **Prerequisites:** Finance — order types, corporate actions. Math — returns, volatility, Sharpe, drawdown. Programming — Python/pandas; AI generates code, learner must read it.
- **Tools:** Python (pandas/NumPy), own engine or backtesting.py/VectorBT; Excel for small checks. **Data:** Adjusted OHLCV, universe history, cost schedule.
- **Workflow:** (1) Hypothesis + rules in writing before seeing results. (2) Data audit: adjustments, gaps, survivorship. (3) Signal at close t → execute t+1 (no same-bar fill). (4) Apply India costs + slippage. (5) Metrics + benchmark. (6) Walk-forward / OOS split. (7) Sensitivity: perturb parameters ±20% — cliff = overfit. (8) Report limitations.
- **Formulas:** CAGR; max drawdown = max peak-to-trough decline; Sharpe = (R−Rf)/σ; Sortino (downside σ); profit factor = gross win/gross loss; expectancy = win%·avg win − loss%·avg loss.
- **Worked example:** EMA20/50 crossover on Nifty 50 stocks, 2015–2025, costs on vs off — cost drag is the headline number.
- **Mistakes:** Look-ahead (using today's close to trade today), survivorship universe, optimising on full sample then reporting same sample, ignoring costs/slippage, too few trades, reporting CAGR without drawdown.
- **Limits:** Past regime ≠ future; fills/liquidity approximated; corporate actions and delistings often missing in free data.
- **Professional implementation:** Versioned code + frozen data snapshot + trial count logged (every variant tried counts toward multiple-testing correction); reproducible one-command rerun.
- **Working project:** Backtesting engine: rules DSL or Python functions, India cost model, trade log, equity/drawdown charts, walk-forward splitter, Monte Carlo trade-sequence shuffle.
- **Practical exam:** Given a glowing backtest report, find the leak (planted look-ahead or survivorship) and quantify how much return it explains.

## 5. Module 5 — TradingView + Pine Script
> **Advertised vs Verified:** ✅ Emulator defaults flatter: zero commission, zero slippage, guaranteed limit fill at touch, assumed intrabar path, next-bar-open fills; docs warn lookahead/selection/overfitting; report truncates at 9,000 trades default (Stage 1 §A, TradingView docs).

- **What:** Charting, indicators, and strategy scripts (Pine) with visual backtest on TradingView data.
- **Problem:** Beginners need fast visual feedback on rules before building infrastructure.
- **Why professionals use it:** Prototyping and communication; production validation happens in own engine with own data/costs.
- **Prerequisites:** Finance — OHLC, timeframe. Math — moving averages, RSI. Programming — Pine basics (series, `ta.*`, strategy orders).
- **Tools:** TradingView (free tier limits), Pine editor. **Data:** TradingView feed — licensing/adjustment rules differ from exchange files; note dividend adjustment settings.
- **Workflow:** (1) Indicator first, plot signals. (2) Convert to strategy with explicit entry/exit. (3) Set Properties: commission, slippage ticks, pyramiding, margin, calc on bar close. (4) Deep backtest / bar magnifier where available. (5) Export trade list; replicate headline metrics in Python. (6) Disclose all properties with any screenshot.
- **Formulas:** EMA α=2/(N+1); RSI = 100 − 100/(1+RS); ATR for stops/position size = risk₹ / (k·ATR).
- **Worked example:** EMA crossover strategy with defaults vs realistic properties — same script, materially different equity curve; screenshot both.
- **Mistakes:** Repainting indicators (`request.security` lookahead), default zero costs, intrabar assumption on daily bars, optimising inputs on the visible chart, treating alert = execution.
- **Limits:** Data history/depth by plan; no delivery/bhavcopy fields; no portfolio-level multi-asset backtest parity with own engine.
- **Professional implementation:** Pine as spec/prototype; Python engine as source of truth; property sheet attached to every result.
- **Working project:** Pine strategy pack (EMA cross, RSI mean-reversion, Darvas breakout) each with realistic properties + Python replication note.
- **Practical exam:** Fix a repainting script and a zero-cost strategy; explain each change's effect on reported return.

## 6. Module 6 — "Bullsat" Automation ❓
> **Advertised vs Verified:** ❓ No public Bullsat trading platform found; bullsat.com is a dissolved aerospace company; possibly misspelling/private/"BullsAi" (named in one unverified Trustpilot allegation); BullView is a different vendor — do not conflate (Stage 1 §C/§D). ✅ SEBI retail-algo framework: broker principal/provider agent, order tagging, no open APIs, static-IP whitelist, OAuth+2FA, exchange empanelment, kill-switch, black-box ⇒ RA + research report (Stage 1 §A). **This module teaches automation as a concept; the named product is unverified until exact URL supplied.**

- **What:** Turning validated rules into scheduled signal generation, paper trading, alerts, and — only through compliant broker channels — order placement with risk controls.
- **Problem:** Manual execution is slow, emotional, and un-auditable; naive automation is fast, emotional-free, and can lose money at machine speed.
- **Why professionals use it:** Consistency, audit trail, risk limits enforced in code — after validation, never instead of it.
- **Prerequisites:** Modules 4+9 (backtest + validation) are hard gates. Programming — APIs, auth, scheduling, logging. Finance — order types, margins, circuit limits.
- **Tools:** Broker APIs (per SEBI framework via empanelled provider/broker), paper-trading simulator, alerting (email/Telegram), scheduler. **Data:** Live/delayed feed per licence; order/position state.
- **Workflow:** (1) Paper trade ≥30 sessions with audit log. (2) Risk limits: per-trade, per-day loss kill-switch, max positions, price sanity bands. (3) Idempotent orders, reconciliation vs broker state. (4) Failure drills: disconnect, duplicate order, stale data → halt. (5) Compliance check: tagging, empanelment, RA rules for black-box. (6) Tiny-size live only after gates; scale by evidence.
- **Formulas:** Position size = risk budget / stop distance; daily loss limit as % capital; slippage realised = fill − signal price.
- **Worked example:** Paper engine replays bhavcopy day-by-day for a Darvas strategy; compare paper fills vs next-open fills — execution gap quantified.
- **Mistakes:** Automating an unvalidated backtest; no kill-switch; credentials in code; ignoring circuit/liquidity; treating vendor "live deployment" marketing as compliance.
- **Limits:** Retail algo rules constrain APIs/static IP ✅; vendor claims untested; latency/co-location not retail-relevant but fill quality is.
- **Professional implementation:** Paper-first, audit-logged, reconciled, kill-switch tested, compliance-mapped; live capital is a separate approval decision.
- **Working project:** Paper-trading engine: virtual capital, simulated orders at next open + slippage model, positions/P&L, risk limits, audit log, daily report.
- **Practical exam:** Tabletop failure drill — feed freezes mid-session with open position; write the runbook actions in order.

## 7. Module 7 — Advanced AI Dashboards
> **Advertised vs Verified:** 📣 Portfolio/options/MF/market dashboards advertised. ✅ User already owns working equivalents (Top 1% Screener, MF NAV tab 14,561 schemes, indices GTT, sectorwise, F&O PCR) — teach from these; dashboard beauty ≠ strategy validity (spec's own warning).

- **What:** Consolidating screening, portfolio, options, MF, breadth, sector, strategy and risk views into one monitored surface with as-of labels and coverage honesty.
- **Problem:** Data scattered across sites/sheets; stale numbers presented as live.
- **Why professionals use it:** Monitoring and decision hygiene — one place where staleness, coverage, and risk are visible.
- **Prerequisites:** Modules 2–4 concepts. Programming — HTML/JS or Streamlit/Plotly; SQL basics.
- **Tools:** Streamlit or web artifact; Plotly; scheduled refresh. **Data:** Bhavcopy, F&O bhavcopy, AMFI NAVAll, fundamentals cache — each with source + as-of + coverage.
- **Workflow:** (1) Define each panel's decision it supports. (2) Data contract: source, refresh, staleness label, missing-data behaviour. (3) Build panels: breadth, sectors, watchlist vs GTT distance, portfolio risk, options PCR/max-pain, MF NAV search. (4) Alerts on thresholds, not noise. (5) Audit: every number traceable to source file/date.
- **Formulas:** Portfolio beta/weights; options PCR = put OI/call OI; max pain; breadth = % above 200DMA; distance-to-trigger = GTT/CMP − 1.
- **Worked example:** Indices GTT distance panel: 53/54 "Yes" labels collapse to 10 within 2% — ranking by distance is the design lesson (user's Dec 26 build).
- **Mistakes:** No as-of labels; partial data shown as complete; red/green without base rates; auto-refresh hammering sources/robots violations.
- **Limits:** Free sources delayed/partial (screener.in top-25/sector; eqsis partial); CORS blocks local-file live fetch — label it.
- **Professional implementation:** Data contracts, coverage badges, stale-data alarms, reproducible snapshots.
- **Working project:** Quant dashboard v1 merging screener + indices + MF + F&O + paper P&L with source/as-of/coverage on every panel.
- **Practical exam:** Given a dashboard screenshot, list every number that cannot be trusted and why (stale, partial, undefined).

## 8. Module 8 — AI Research & Decision-Making
> **Advertised vs Verified:** 📣 Research automation, consistency, wealth management. 📣 Return headlines ("30%+", "huge profits") beside educational/no-guarantee disclaimer; no period/benchmark/drawdown/audit/PaRRVA shown (Stage 1 §B). ✅ Registration ≠ performance.

- **What:** Decision process design: thesis writing, position sizing, risk budgeting, review cadence, behavioural guardrails, record-keeping.
- **Problem:** Most retail loss is process failure — no sizing rule, no exit rule, no journal — not lack of stock tips.
- **Why professionals use it:** Survival first: drawdown control and repeatable process compound; prediction doesn't need to be right often if sizing/exits are sane.
- **Prerequisites:** Modules 1–4. Math — expectancy, Kelly (and why fractional), compounding/drawdown asymmetry (−50% needs +100%).
- **Tools:** Decision journal, checklist, portfolio tracker. **Data:** Own trade history — the most underused dataset.
- **Workflow:** (1) Written thesis + invalidation before entry. (2) Size by risk, not conviction. (3) Predefined exit/review date. (4) Journal decision quality separate from outcome. (5) Monthly process audit: rule adherence %, realised vs expected slippage/costs. (6) AI as devil's advocate: generate anti-thesis with sources.
- **Formulas:** Expectancy; Kelly f* = p − (1−p)/b (use fraction); risk of ruin intuition; CAGR vs arithmetic mean gap = σ²/2 drag.
- **Worked example:** Same 55% win-rate strategy at 1% vs 10% risk/trade — Monte Carlo ruin probability difference.
- **Mistakes:** Averaging down without rule; confusing AI confidence with probability; reviewing outcomes only; no benchmark (index fund opportunity cost).
- **Limits:** Behavioural coaching ≠ SEBI-regulated advice; personalised advice requires registered adviser — course stays educational.
- **Professional implementation:** Investment policy statement, journal schema, quarterly audit, benchmark-relative reporting.
- **Working project:** Decision journal + process-audit dashboard (adherence, expectancy realised, cost drag) fed by paper trades.
- **Practical exam:** Audit a sample journal: separate good-process/bad-outcome from bad-process/good-outcome trades.

## 9. Missing layer — Validation Science (not in advertisement)
The advertised curriculum jumps screening → backtest → automation. A professional curriculum inserts this layer between backtest and any automation/paper claim:

| Topic | Core rule | Test / artefact |
|---|---|---|
| Look-ahead bias | Signal at t uses only data available at t; execute t+1 | Truncation leak test: rerun with data cut at t, signals unchanged |
| Survivorship bias | Universe = members as of each historical date, incl. delisted | Membership-history audit |
| Data leakage | Fundamentals usable only after filing date, as first reported | Point-in-time join check |
| Overfitting / multiple testing | Every variant tried raises the hurdle (Bailey & López de Prado ✅) | Trial log; deflated Sharpe; parameter sensitivity cliffs |
| Costs & slippage (India) | STT delivery 0.1% both sides, intraday 0.025% sell, options 0.15% premium, GST/SEBI/stamp/DP (Stage 1 §A, Zerodha displayed) | Cost-on vs cost-off equity curves |
| Walk-forward | Optimise in-sample window → test next window → roll | ≥4 folds, parameters frozen per fold |
| Out-of-sample | Final test set touched once | Locked test period + access log |
| Drawdown & risk-adjusted | CAGR alone is marketing; report max DD, Sharpe, Sortino, Calmar | Full metric sheet + benchmark |
| Paper vs execution | Paper fills flatter; measure gap vs next-open + slippage model | 30+ session paper log vs model |
| Regime change | Bull/sideways/bear splits; strategy must state where it dies | Regime table, kill criteria |
| SEBI algo rules | Broker principal, tagging, static IP, OAuth+2FA, empanelment, kill-switch, black-box ⇒ RA (Stage 1 §A ✅) | Compliance checklist before any live step |
| AI-specific | Cited ≠ verified; code read before run; numbers recomputed | Planted-error exams (Modules 1,4) |

## 10. Dependency map & improved sequence
```mermaid
flowchart TD
  A[Foundations: markets, statements, returns math] --> B[M1 AI research + verification]
  A --> C[M3 Statement analysis]
  A --> D[Data: bhavcopy, adjustments, point-in-time]
  D --> E[M2 Screening]
  C --> E
  E --> F[Technical signals: EMA/RSI/Darvas]
  F --> G[M5 Pine prototyping]
  F --> H[M4 Backtesting engine]
  G --> H
  H --> I[Validation science §9]
  I --> J[Paper trading]
  J --> K[M6 Automation - compliant, gated]
  E --> L[M7 Dashboards]
  J --> L
  B --> M[M8 Decision process + journal]
  I --> M
```
| Order | Block | Why here (vs advertised order) |
|---|---|---|
| 1 | Foundations + data literacy | Advertisement starts with tools; without statements/returns/data concepts every later module is button-pressing |
| 2 | M1 AI research + verification | Verification habit must precede AI-generated analysis everywhere else |
| 3 | M3 Statement analysis | Fundamentals before screening, else screen factors are meaningless numbers |
| 4 | M2 Screening | Now factors are understood; universe/point-in-time discipline taught with it |
| 5 | Technical signals + M5 Pine | Visual prototyping after data discipline, with emulator-default warnings ✅ |
| 6 | M4 Backtesting (own engine) | Pine is prototype; own engine with India costs is truth |
| 7 | §9 Validation science | The missing gate — before paper/automation claims |
| 8 | Paper trading → M6 automation | SEBI-gated ✅; Bullsat ❓ replaced by compliant concept + paper engine |
| 9 | M7 Dashboards | Build last, on validated data contracts — else pretty lies |
| 10 | M8 Decision process | Capstone: journal/audit over paper record |

## 11. Gap analysis vs professional quant curriculum
| Professional component | Advertised? | Gap severity |
|---|---|---|
| Validation science (§9) | No | **Critical** — automation without it is hazard |
| Point-in-time / survivorship data | No | Critical for any backtest claim |
| India cost model | No | High — cost drag decides intraday viability |
| Statistics: hypothesis testing, multiple testing | No | High |
| Portfolio construction / risk budgeting | Partial (M8 wealth) | High |
| Options Greeks/risk (dashboard ≠ understanding) | Dashboard only | Medium |
| Market microstructure / liquidity / circuits | No | Medium |
| Data licensing & SEBI algo compliance | No | High if automation taught |
| Programming foundations (Python/SQL/git/testing) | Implied via AI | Medium — AI code unread is debt |
| Behavioural/process audit | Partial | Medium |
| PEAK methodology | Named only ❓ | Unassessable — teach statements directly |

## 12. Stage 2 outputs & Stage 3 recommendation
**Delivered:** 8-module knowledge map (advertised vs verified separated), validation-science layer, dependency map, improved sequence, gap analysis. **Unresolved:** Bullsat identity ❓, PEAK rules ❓, ticket/contract terms, credential/performance verification — carried from Stage 1, none block Stage 3. **Assumptions:** direction defaults provisional (both Academy+Lab, India+USA, hybrid data, free-first) pending user confirm before PRD.
**Stage 3 recommendation:** Build ELI5-to-expert course skeleton on the §10 sequence — 4 levels, lesson template per skill spec, Module 1 (AI research + verification) and Foundations written fully as the quality bar, remaining modules as detailed lesson plans; reuse user's screener/tracker as lab assets. Confirm direction defaults first (one tap) or proceed provisional.
