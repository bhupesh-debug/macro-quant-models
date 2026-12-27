# Stage 4 — Practical Labs & Projects
## Stock Market Class / Course REA · 27 Dec 2026 · paper/educational only, not advice
Direction confirmed: both Academy+Lab, India+USA, hybrid, free-first. Inputs: Stage 1 ledger, Stage 2 §10 sequence, Stage 3 course (M3 §6, M2 §7 plans expanded here to full template).

## 0. What actually ran vs specified (read first)
**Ran on real cached data:** lab code in `lab/` (data contracts, fundamentals, screener, backtest, validation), **8/8 unit tests pass**, Experiments 1–3 executed on 19 sessions (30 Nov–24 Dec 2026, 496 Nifty-500 symbols from bhavcopy cache; Dec 25 holiday-duplicate file detected and skipped). **Reproduction check passed:** Dec 24 screen = **★28, extreme-print 4** — exactly the Top 1% Screener baseline.
**Honest results:** the window was a down market (equal-weight benchmark mean −2.73%, median −3.49%). All three strategies lost money net of India costs (round-trip 0.323%): EMA5/10 cross mean −2.35%/trade (33 trades, win 24%), ★ top-20 mean −2.02% (160 trades, win 31%), 10-day breakout+volume mean −1.89% (72 trades, win 40%). Shuffle/sign-flip p ≈ 0.89–1.00 — no evidence of edge; 19 sessions is far too short to judge any strategy, which is itself the lesson. Leakage checks pass (signal unchanged when future rows deleted).
**Specified, not run:** Experiments 4–10 (need longer history / point-in-time fundamentals / options data), USA screen, paper-trading engine UI, dashboards. Fundamentals cache is as-of 26 Dec 2026 — using it in earlier backtests would be look-ahead, so Exp 6 is blocked until point-in-time snapshots accumulate.

## 1. Lab components built (dependency order)
| # | Component | File | What it does | Verified |
|---|---|---|---|---|
| 1 | Data contracts/ingestion | `lab/data_contracts.py` | Schema validation, EQ filter, bad-row count, **holiday-duplicate guard** (MD5), point-in-time panel | Dec 25 duplicate skipped; 0 bad rows |
| 2 | Fundamental engine v1 | `lab/fundamentals.py` | Quality score −4..+5, missing=neutral with reason codes, coverage report | Coverage: margin/growth 99.4%, ROE 96%, D/E 92%, targets 92%, earnings 51.4% (n=500) |
| 3 | Screener v2 logic | `lab/screener.py` | ★ prev-5-session averages, multiples capped 3×, ⚠ extreme (>5× vol, <10% delivery, −8) | Dec 24 ★28 / extreme 4 reproduced |
| 4 | Backtest engine v1 | `lab/backtest.py` | Signal close D → enter close D+1 (no same-bar fill), India delivery costs (STT/GST/stamp/exchange/SEBI + slippage bps), metrics | Cost test; no-same-bar-fill test |
| 5 | Validation harness | `lab/validation.py` | Leakage (delete-future) check, OOS split, walk-forward folds, sign-flip shuffle | All 3 experiments leakage-pass |
| — | Experiments runner | `lab/run_experiments.py` → `lab/results/experiments.json` | Exp 1–3 end-to-end | Output in §4 |
Tests: `lab/tests/test_lab.py` — **8 passed** (star, no-star, extreme, costs, missing-neutral, panel dedupe, leakage, no same-bar fill). Run: `cd lab && python3 -m unittest discover -s tests && python3 run_experiments.py` (stdlib only, free-first).
Known limits: quality gate is coarse (many 5.0 ties — percentile ranking is Project 2); D/E from yfinance is percent-like and inconsistent for financials (flagged in code); basket equity curve uses 5%-position approximation, stated; universe is today's Nifty 500 (survivorship-biased, labelled).

## 2. Module 3 — Financial Statement Analysis, full template (8 lessons)
Template per Stage 3 §2 (17 parts), compressed here without dropping parts. PEAK ❓ name-only — taught directly, original material.
### 3.1 Three statements reconciled
Objectives: trace PAT→CFO bridge, spot WC absorption. ELI5: profit is a promise, cash is money in pocket. Analogy: shopkeeper sells on credit. Professional: accrual vs cash, indirect CFO. Terms: PAT, CFO, working capital, accruals. Math: CFO = PAT + depreciation − ΔWC − tax paid… Worked: pick one Nifty name, screener.in vs annual report trace. Demo: M1 prompt pattern on filing PDF. Exercise: bridge worksheet. Case: profit up, CFO negative. Simulation: delay receivables 60 days, recompute. Mistakes: treating PAT as cash. Quiz: CFO<PAT 3 years means? Assignment: bridge + verdict. Answer key + rubric (trace accuracy 40%, citations 30%, interpretation 30%). References: Ind AS 7 / IAS 7, annual report.
### 3.2 Common-size + trend (5–10y)
Objectives: %-of-sales P&L, BS structure. ELI5: every ₹100 sales, where does it go? Analogy: household budget %. Professional: vertical/horizontal analysis. Terms: common-size, CAGR. Math: line/sales, (end/start)^(1/n)−1. Worked: fundamentals-cache export → sheet. Demo: sectorwise compare. Exercise: 5y trend memo, 3 sourced observations. Case: margin expansion from mix vs price. Simulation: sales −20% shock. Mistakes: ignoring base effects. Quiz/assignment/rubric as template. References: company filings, screener.in (partial labelled).
### 3.3 Margins & returns (DuPont)
Objectives: EBITDA/PAT margin, ROE/ROCE, DuPont. ELI5: lemonade stand returns. Professional: ROE = margin × turnover × leverage. Math: identity must multiply back. Worked: Finance sector ROCE compare (top-25 partial). Demo: lab `quality_score` reasons. Exercise: decompose two banks (NIM/GNPA template). Case: high ROE via leverage. Simulation: leverage ×2. Mistakes: ROE without leverage check. Quiz: ROE 25%, D/E 3 — quality? Assignment + rubric. References: DuPont, RBI bank metrics.
### 3.4 Leverage & coverage
Objectives: D/E, net debt/EBITDA, interest cover, maturity reading. ELI5: borrowed ladder. Professional: covenants, refinancing risk. Math: cover = EBIT/interest. Worked: filing notes extraction (M1 prompts). Demo: D/E data-quality trap (yfinance percent-like values). Exercise: leverage verdict with citations. Case: NBFC ALM mismatch. Simulation: rates +200bps. Mistakes: book debt only, ignore leases/guarantees. Quiz/assignment/rubric. References: Ind AS 109/116.
### 3.5 Cash quality & red flags
Objectives: CFO/PAT, accruals, receivables/inventory vs sales, capitalised costs, auditor remarks. ELI5: detective work. Professional: Beneish-style signals, not proof. Math: accrual ratio. Worked: two-company A/B on real filings. Demo: red-flag checklist. Exercise: 3 flags or clean bill, evidenced. Case: channel stuffing pattern. Simulation: plant errors, find them. Mistakes: one flag = fraud claim. Quiz/assignment/rubric (evidence grade). References: SEBI LODR, auditor report.
### 3.6 Working capital & capex
Objectives: WC days, capex vs depreciation, maintenance vs growth. ELI5: money stuck in godown. Math: DSO+DIO−DPO, FCF = CFO−capex. Worked: India+US pair cash-flow lab. Demo: FCF bridge sheet. Exercise: bridge + verdict. Case: growth eating cash. Simulation: WC days +30. Mistakes: FCF without maintenance capex. Quiz/assignment/rubric. References: filings, EDGAR.
### 3.7 Valuation I: multiples & comps
Objectives: PE/EV-EBITDA/P-B with cycle/sector context. ELI5: price per kilo. Professional: comps selection, outliers. Math: EV = mcap + net debt. Worked: audit sectorwise derived P/E÷growth (user formula verified Dec 26). Demo: comps table. Exercise: outliers explained. Case: cyclical peak PE trap. Simulation: earnings −30%. Mistakes: PE on peak earnings. Quiz/assignment/rubric. References: Damodaran (free), filings.
### 3.8 Valuation II: DCF + sensitivity
Objectives: FCF forecast, WACC intuition, terminal-value share. ELI5: tree's future fruits today. Math: PV = Σ FCF/(1+r)^t + TV. Worked: spreadsheet DCF, TV>80% warning drill. Demo: sensitivity grid. Exercise: valuation **range** + assumptions, no point target. Case: reverse-DCF implied growth. Simulation: WACC ±1%. Mistakes: false precision. Quiz/assignment/rubric. References: Damodaran, RBI risk-free.
**Module project:** Fundamental engine v1 — built (§1 #2). **Exam:** unseen annual report, 90 min, ratios + 3 red flags + range, citations mandatory.

## 3. Module 2 — Stock Screening India+USA, full template (7 lessons)
### 2.1 Universe & point-in-time discipline
Objectives: freeze universe + as-of, survivorship. ELI5: class photo vs today's class. Professional: membership history, delisted names. Math: bias direction. Worked: Nifty 500 file, Dec 24 ★28 reproduced by lab code. Demo: `data_contracts` dedupe guard. Exercise: universe audit. Case: backtest on today's winners. Simulation: remove delisted, watch returns inflate. Mistakes: silent universe drift. Quiz/assignment/rubric. References: NSE index methodology.
### 2.2 Factors I: fundamental
Objectives: PE/ROE/ROCE/debt/growth with filing as-of dates. ELI5: report card with date. Professional: point-in-time fundamentals. Math: percentile ranks. Worked: cache coverage (earnings 51% — no flag ≠ no results). Demo: `fundamentals.coverage`. Exercise: coverage honesty check. Case: restated earnings look-ahead. Simulation: lag fundamentals 45 days. Mistakes: today's ratios in old backtest. Quiz/assignment/rubric. References: EDGAR, BSE/NSE filings.
### 2.3 Factors II: technical/liquidity
Objectives: EMA stack, RSI, volume/delivery multiples, Darvas, CPR/NCPR. ELI5: crowd footprints. Professional: factor definitions from code. Math: multiples vs prev-5 averages. Worked: Top 1% teardown (★, cap 3×, ⚠ −8). Demo: `screener.screen`. Exercise: write definitions from code. Case: JUBLINGREA spike. Simulation: volume ×80, delivery 6%. Mistakes: uncapped multiples. Quiz/assignment/rubric. References: Stage 2 §2.
### 2.4 Ranking & scoring
Objectives: percentile/z-score, sector-relative, weights Σw=1. ELI5: exam ranks. Math: z=(x−μ)/σ, winsorise. Worked: rebuild score 20 stocks in sheet vs screener. Demo: quality ties problem (many 5.0). Exercise: replication ±rounding. Case: sector bias (banks' ROE). Simulation: weight perturbation. Mistakes: hidden weights. Quiz/assignment/rubric. References: factor literature.
### 2.5 Quality gates & reason codes
Objectives: missing=neutral, earnings flag, caution-not-veto. ELI5: traffic light, not wall. Professional: gate design memo. Worked: Dec 26 JUBLINGREA #1→#7 HTML vs #1⚠ Space. Demo: reason codes in lab. Exercise: gate memo. Case: veto kills winners. Simulation: gate on/off. Mistakes: missing=zero. Quiz/assignment/rubric. References: Stage 3 §7.
### 2.6 USA screen equivalent
Objectives: EDGAR + Stooq, no delivery → labelled substitutes. ELI5: same game, different ground. Professional: schema diff India/USA. Math: cost model US (spread/SEC-FINRA). Worked: S&P 500 mini-screen 50 (specified, not run). Demo: schema mapping. Exercise: diff table. Case: short-interest substitute limits. Simulation: spread widening. Mistakes: copying India factors blindly. Quiz/assignment/rubric. References: SEC EDGAR, Stooq terms.
### 2.7 Screen-as-strategy honesty
Objectives: candidates ≠ signals. ELI5: shortlist ≠ selection. Professional: freeze + diary-check. Worked: Exp 2 result (−2.02% mean) as humility case. Demo: frozen snapshot commit. Exercise: 4-week diary, no peeking edits. Case: screen that "worked" in-sample. Simulation: shuffle ranks. Mistakes: marketing screen as strategy. Quiz/assignment/rubric. References: Stage 2 §9.
**Module project:** Screener v2 — logic built (§1 #3); configurable weights/CSV = Project 2. **Exam:** diagnose survivorship-biased screen.

## 4. Experiments — 10 specified, 3 run
Common: benchmark = equal-weight universe same window; costs India delivery 0.323% round-trip + 5bps slippage/side; entry D+1 close; hold 5 sessions unless stated; metrics mean/median/win/profit-factor/approx DD; limitations: 19 sessions, survivorship universe, close-price fills.
| # | Experiment | Hypothesis | Train/Validate/Test | Status / result |
|---|---|---|---|---|
| 1 | EMA5/10 cross (EMA20/50 needs longer history) | Momentum cross beats benchmark | OOS split 60/40 | **Ran: −2.35% mean, 33 trades, win 24%** (all signals fell in test window — train empty, stated) |
| 2 | ★ top-20 accumulation | Delivery-backed accumulation persists 5d | Train 120 / OOS 40 trades | **Ran: −2.02% / OOS −1.98%, win ~31%** |
| 3 | 10d breakout + volume>1.5× | Breakout+volume confirms | Train 20 / OOS 52 | **Ran: −1.89%, win 40%, best of three, still negative** |
| 4 | EMA20/50 + RSI confirm | RSI filter cuts whipsaw | Needs ≥1y history | Specified |
| 5 | Darvas breakout + delivery | Box breakout with delivery > volume-only | Needs 60-session boxes | Specified |
| 6 | Quality+momentum | Fundamental gate improves ★ | Blocked: point-in-time fundamentals | Specified |
| 7 | Bull/bear/sideways regimes | Edge is regime-dependent | Needs multi-year | Specified |
| 8 | Position sizing risk limits | Sizing controls DD more than signal | Monte Carlo on Exp1–3 trades | Specified (code-ready) |
| 9 | Monte Carlo trade sequence | DD distribution vs single path | Bootstrap trades | Specified (code-ready) |
| 10 | Walk-forward optimisation | WF beats single split honesty | Folds defined in harness | Specified |
Interpretation: in a −2.7% tape, long-only momentum/accumulation baskets lost roughly benchmark-like amounts; costs were ~0.32% of the ~2% loss. No edge claimed. Next data step: accumulate bhavcopy history (daily cache already growing) or licensed/free longer history with terms respected.

## 5. Progressive projects (≥5)
1. **Data contract pack** (done): ingestion + dedupe + validation tests.
2. **Screener v2 configurable**: percentile ranks (fix 5.0 ties), weights config, reason codes, CSV export.
3. **Fundamental engine v2**: sector templates (bank NIM/GNPA), comps table, DCF range sheet.
4. **Backtest engine v2**: portfolio-level equity curve (replace 5% approx), corporate-action handling, USA cost model.
5. **Validation harness v2**: Monte Carlo (Exp 8/9), walk-forward runner (Exp 10), trial-log/multiple-testing counter.
6. **Paper-trading prototype**: virtual capital, order/position/P&L/audit logs, risk limits — Stage 5/6, no live orders.
7. **Dashboard**: screener+experiments+paper in one view (reuse Top 1% Space patterns).

## 6. Stage 5 recommendation
Simulations & assessment + product feasibility: run Exp 8/9 Monte Carlo on existing trades, build paper-trading prototype (Project 6), expand Technical/Pine + Validation modules to full template, then PRD gate. Data priority: lengthen history before any strategy conclusion.
