# Stage 5 — Simulations, Assessment & Feasibility
## Stock Market Class / Course REA · 27 Dec 2026 · paper/educational only, not advice
Inputs: Stage 1–4, Extreme Flag sheet (27 Dec). User decision: test delivery% ≥ 30 properly, **do not change the screener** — screener untouched.

## 0. Headline (read first)
Pre-registered test on untouched Oct–Nov 2026 data: delivery ≥30 gate **met the pre-stated decision rule** (diff +0.22%/trade, permutation p=0.014, better in 3/3 folds) — but the gated basket itself earned **≈0.00%/trade** in a +2.88% benchmark window. Translation: delivery% appears to filter out some worse ★ names; it does **not** make the ★ strategy profitable or benchmark-beating. No screener change made or recommended yet; multi-regime history + user decision still required.

## 1. Delivery ≥30 hypothesis — pre-registered confirmatory test
**Pre-registration:** `lab/PREREG_delivery30_2026-12-27.md`, sha256 `d8382484…26a7d`, written before fetching/looking at pre-December data. Discovery sample (30 Nov–24 Dec, where threshold was found among several variants) excluded from confirmatory stats.
**Data:** 42 NSE Full Bhavcopy archive files fetched politely (sequential, 1s delay) for 1 Oct–27 Nov 2026 → 38 sessions after holiday-duplicate guard skipped 4 byte-identical holiday files (2/20 Oct, 10/24 Nov); 496 symbols (today's Nifty 500, survivorship-biased, labelled); 0 bad rows. Stored `lab/data_history/` (17 MB), tracker cache untouched.
**Frozen rules:** ★ excl. ⚠ extreme, top-20 by lab score; gate = signal-day DELIV_PER ≥30 applied before top-20, no backfill; entry D+1 close, 5-session hold, India costs round-trip 0.323%.

| Basket | Trades | Mean/trade | Median | Win | Profit factor |
|---|---|---|---|---|---|
| Baseline ★ top-20 | 657 | −0.21% | −0.23% | 48.1% | 0.90 |
| + delivery ≥30 | 653 | **+0.01%** | +0.13% | 50.5% | 1.00 |
| **Diff** | | **+0.22%** | | +2.4pp | |

Benchmark (equal-weight universe, same window): **+2.88% mean** — both baskets badly lag a rising tape; overlapping 5-day holds make trade counts flatter effective sample size (~33 signal days, not 657 independent bets).

**Walk-forward folds (params frozen, chronological thirds):** diff +0.12% / +0.02% / +0.49% — gated ≥ baseline 3/3, but fold 2 was a strong up-move for both (+2.18% vs +2.20%) and folds 1/3 lost money both ways. Halves: +0.02% / +0.41%.
**Inference:** date-block bootstrap (2,000 draws) 95% CI for diff **[−0.06%, +0.51%]**, P(diff>0)=93.3%. Within-date delivery-label permutation (500 draws) **p=0.014** — shuffling delivery% among ★ candidates rarely reproduces the improvement, so the gate is picking something real in this window, not just shrinking the basket.
**Decision rule (stated in prereg):** supported iff diff>0, CI lower >−0.2%, perm p<0.10, ≥2/3 folds → **all four met: "supported, weak"**.
**Honest limits:** 38 sessions, one market phase, survivorship universe, close-price fills, overlapping trades, threshold born in discovery data (this test is one clean trial, not proof), gated expectancy ≈0 before any extra real-world friction. Next evidence step: accumulate 6–12 months incl. a down regime, re-run frozen rules; only then discuss a screener badge/filter with user. ⚠ extreme flag remains caution-only (Stage 4/Extreme sheet).

## 2. Monte Carlo Exp 8/9 (trade-sequence bootstrap, 2,000 trials)
Sequential compounding approximation, stated. Discovery = Dec window trades, Test = Oct–Nov.
| Basket | Risk/trade | Median final | P(final<0) | Median max DD | Worst-5% DD |
|---|---|---|---|---|---|
| Test baseline (657) | 5% | −6.8% | 84% | −10.9% | −19.3% |
| Test gated (653) | 5% | +0.2% | 49% | −7.4% | −14.1% |
| Test gated | 1% | +0.1% | 48% | −1.5% | −3.0% |
| Test gated | 10% | −0.1% | 50% | −14.4% | −26.5% |
| Discovery gated (260) | 5% | −3.2% | 81% | −5.3% | −9.7% |
Lesson (Exp 8): sizing scales drawdown ~linearly and cannot fix expectancy ≈0 — at 10% risk the same gated trades carry −26% worst-5% DD for no median gain. Exp 9: single-path backtest DD understates distribution; report percentiles, never one curve. Code `lab/montecarlo.py`, results `lab/results/stage5.json`.

## 3. Paper-trading prototype (Project 6, built)
`lab/paper.py`: virtual capital, buy/sell with slippage + India costs, positions/avg price, realised P&L, risk limits in code (max positions, max position %, daily-loss kill-switch), append-only JSONL audit log. **No broker/live-order surface exists in the module.**
Demo replay: gated basket signal 20 Nov 2026 (20 symbols), enter 23 Nov, exit 1 Dec, ₹10L capital, 5%/name → equity ₹10,13,278 (**+1.33%**, realised ₹14,407, 40 orders, audit `lab/results/paper_audit.jsonl`). One basket, one week — plumbing proof, not performance evidence.
Tests: **12/12 pass** (`lab/tests/`, incl. kill-switch, size/position limits, MC negative-edge).

## 4. Technical Signals + Pine module — full template (7 lessons)
Template Stage 3 §2 (17 parts), compressed without dropping parts. Emulator defaults flatter ✅ Stage 1.
### 5.1 OHLC, timeframes, EMA/RSI/ATR
Objectives: compute EMA/RSI/ATR, state lag. ELI5: recent speed vs long pace. Analogy: runner. Professional: EMA α=2/(N+1), RSI=100−100/(1+RS), ATR stops. Terms: timeframe, lag, Wilder smoothing. Math: worked EMA20 by hand on 30 closes. Example: ★ close>prev-5 avg as mini-trend. Demo: chart vs lab values. Exercise: hand-compute + verify. Case: EMA whipsaw sideways. Simulation: lag vs noise slider. Mistakes: treating cross as prediction. Quiz: EMA50 rises while price falls — how? Assignment: indicator sheet. Key+rubric (accuracy 50%, lag explanation 50%). Refs: Pine docs ✅.
### 5.2 Darvas box + CPR/NCPR
Objectives: box from prior 60 sessions (user tracker), narrow CPR. ELI5: price in a room, door on top. Professional: box top/bottom, breakout volume confirm. Math: box width %. Example: Dec 24 tracker In Box 438/Breakdown 59/Breakout 3. Demo: tracker states. Exercise: classify 20 names. Case: breakout without volume (Dec 24 three). Simulation: widen/narrow box. Mistakes: box including today (leak). Quiz/assignment/rubric template. Refs: Darvas, Stage 2.
### 5.3 Chart patterns — deterministic, weak evidence
Objectives: swing-pivot detection ≠ AI. ELI5: shapes people see in clouds. Professional: user's patterns.py rules, backtest humility (Double Top median +1.99%/62.7%, bullish mostly negative — user Dec 22). Math: base rates. Example: patterns + ★ confluence. Demo: Patterns tab. Exercise: evidence-grade memo. Case: pattern that "always works" cherry-picked. Simulation: shuffle prices, patterns still appear. Mistakes: naming ≠ edge. Quiz/assignment/rubric. Refs: user backtest sheet.
### 5.4 Pine I: indicators
Objectives: series, ta.*, plot, no repaint. ELI5: recipe card for chart. Professional: barstate, history referencing. Math: series indexing. Example: EMA/RSI indicator. Demo: Pine editor. Exercise: script + screenshot with settings. Case: future leak via request.security. Simulation: bar replay. Mistakes: repainting. Quiz/assignment/rubric (code read aloud). Refs: Pine language docs.
### 5.5 Pine II: strategies + properties
Objectives: entries/exits, commission/slippage/pyramiding/calc-on-close explicit. ELI5: pretend shop with real bills. Professional: emulator assumptions ✅ (zero defaults, guaranteed limit fill, intrabar path, 9,000-trade truncation). Math: cost drag/trade. Example: EMA-cross defaults vs realistic — curves compared. Demo: properties panel. Exercise: property sheet attached. Case: screenshot marketing. Simulation: slippage ×3. Mistakes: default zero costs. Quiz/assignment/rubric. Refs: TradingView strategy docs ✅.
### 5.6 Repainting & lookahead in Pine
Objectives: request.security traps, deep backtest/bar magnifier limits. ELI5: peeking at tomorrow's newspaper. Professional: lookahead_on/off, confirmed bars. Math: leak return share. Example: planted repaint fix (exam). Demo: bar replay diff. Exercise: fix + explain. Case: 90% win-rate repaint. Simulation: remove future bars. Mistakes: alert = execution. Quiz/assignment/rubric. Refs: Pine docs, Stage 2 §5.
### 5.7 Pine → Python replication
Objectives: export trades, replicate metrics in own engine. ELI5: two calculators must agree. Professional: tolerance, data diff (adjustments, delivery fields absent in TV). Math: metric diff %. Example: EMA-cross trade-list diff. Demo: lab backtest. Exercise: replication report. Case: dividend adjustment mismatch. Simulation: cost mismatch hunt. Mistakes: trusting one engine. Quiz/assignment/rubric. Refs: lab code.
**Project:** Pine pack (EMA cross, RSI mean-reversion, Darvas) + replication notes. **Exam:** fix repaint + zero-cost strategy, explain return effects.

## 5. Validation Science — full template (8 lessons, hard gate)
### V1 Look-ahead & leakage
Objectives: point-in-time joins, filing-date rule. ELI5: exam answers before exam. Professional: truncation test. Math: leak inflates Sharpe. Example: fundamentals cache as-of Dec 26 in Dec backtest = leak (Exp 6 blocked). Demo: lab leakage_check. Exercise: truncation on own engine. Case: restated earnings. Simulation: delete future, signals must not change. Mistakes: same-bar fill. Quiz/assignment/rubric. Refs: CFA bias ✅.
### V2 Survivorship & universe history
Objectives: delisted/membership India+USA. ELI5: class photo of survivors. Professional: membership history, delisting returns. Math: bias direction/size. Example: today's Nifty 500 universe in Oct test — labelled in §1. Demo: universe audit. Exercise: quantify with removed names. Case: backtest on winners. Simulation: drop losers, watch returns rise. Mistakes: silent drift. Quiz/assignment/rubric. Refs: NSE methodology.
### V3 Overfitting & multiple testing
Objectives: trial counting, deflated Sharpe intuition. ELI5: lottery winners look skilled. Professional: Bailey & López de Prado ✅, trial log. Math: expected max Sharpe grows with trials. Example: delivery threshold sensitivity curve = trials, hence prereg §1. Demo: trial-log retrofit. Exercise: hurdle recompute. Case: 100 EMA combos, best reported. Simulation: pure-noise strategy search. Mistakes: undisclosed trials. Quiz/assignment/rubric. Refs: Bailey–López de Prado.
### V4 Walk-forward
Objectives: ≥4 folds, params frozen per fold (or no fitting at all). ELI5: practice matches before final. Professional: anchored/rolling, embargo. Math: fold metric dispersion. Example: §1 folds +0.12/+0.02/+0.49 diffs. Demo: validation.walk_forward. Exercise: fold table + verdict. Case: one lucky fold. Simulation: regime shift fold. Mistakes: refit on test. Quiz/assignment/rubric. Refs: Stage 1 practitioner source.
### V5 Out-of-sample discipline
Objectives: locked test set, touched once, access log, pre-registration. ELI5: sealed answer key. Professional: prereg hash (this stage: sha256 before fetch). Math: none — process. Example: §1 prereg. Demo: hash + timestamp. Exercise: prereg own hypothesis. Case: peeking then "confirming". Simulation: discovery vs confirmatory split. Mistakes: threshold shopping. Quiz/assignment/rubric. Refs: prereg §1.
### V6 Regime analysis
Objectives: bull/sideways/bear splits, kill criteria. ELI5: umbrella in summer. Professional: regime labels ex-ante, not ex-post. Math: conditional expectancy. Example: Dec down-tape vs Oct–Nov up-tape ★ results. Demo: regime table. Exercise: kill criteria written. Case: bull-only strategy marketed always-on. Simulation: bear replay. Mistakes: regime labels from future. Quiz/assignment/rubric. Refs: Stage 4 Exp 7 spec.
### V7 Monte Carlo & sizing
Objectives: sequence shuffle, risk-of-ruin vs risk/trade. ELI5: same cards, shuffled order. Professional: bootstrap limits (iid assumption, overlap). Math: DD percentiles §2. Example: gated 1% vs 10% risk DD −3.0% vs −26.5% worst-5%. Demo: montecarlo.py. Exercise: sizing policy. Case: Kelly full-size ruin. Simulation: ruin probability. Mistakes: sizing fixes edge. Quiz/assignment/rubric. Refs: §2.
### V8 Validation report
Objectives: metric sheet + limitations + reproducibility pack. ELI5: lab report anyone can redo. Professional: peer reproduction gate. Math: full sheet, no CAGR-only. Example: §1 as model report. Demo: one-command rerun (`run_stage5.py`). Exercise: capstone-style report. Case: glowing report, planted leak. Simulation: partner reproduction. Mistakes: hiding trials. Quiz/assignment/rubric. Refs: Stages 1–5.
**Gate exam:** validation report reproduced by second learner from repo + frozen data. Fail = repeat block.

## 6. Assessment system (Stage 5 update)
Hard gates unchanged (Foundations → M1 planted-error → Validation peer-reproduction → 30 paper sessions → capstone viva; capstone returns weight **0%**). New artefacts wired in: preregistration (V5) mandatory before any confirmatory test; Monte Carlo percentile sheet (V7) mandatory in every strategy report; paper audit log (Project 6) is the 30-session evidence format; trial log counts discovery variants (delivery thresholds = disclosed trials). Simulation assessments: noise-search overfitting lab (V3), bear-replay (V6), kill-switch drill (paper), dashboard stale-number hunt (M7). Grading: evidence 25 / validation 30 / reproducibility 20 / risk-process 15 / communication 10.

## 7. Product feasibility — Academy vs Lab → PRD gate
| Dimension | Academy (learning) | Lab (software) |
|---|---|---|
| Proof so far | 68-lesson course, 27 lessons full-template (F+M1+M3+M2+Technical+Validation), gates defined | Working code: data/fundamentals/screener/backtest/validation/paper/MC, 12/12 tests, reproducible runs |
| User assets reused | Screener/tracker as labs | Top 1% Space+HTML, bhavcopy caches, MF/indices/sectorwise |
| Cost (free-first) | Writing time only | Stdlib Python, free archives; data licensing is the constraint (NSE redistribution/tick paid ✅) |
| Risk | Advice-boundary (stay educational, no personalised calls) | Data terms, survivorship/point-in-time gaps, users mistaking paper for edge |
| Moat/honesty edge | Validation-first vs return-headline market (Stage 1) | Coverage/as-of honesty, prereg + trial logs built in |
**Recommendation: PRD gate = GO for both, Lab-first MVP** (Academy lessons already ride on Lab artefacts; Lab proves components, Academy packages them). PRD must lock: data contracts + licensing labels, prereg/trial-log as P0 features, paper-only boundary, no live orders, India+USA schema diff, success metrics = reproducibility/coverage/gate pass rates — **never user returns**. Kill/pivot criteria: if 6-month frozen-rule retest shows gated expectancy ≤0 and no other component validates, Lab stays research/teaching tool, no strategy marketing — Academy continues.
**Stage 6 next:** PRD (P0/P1/P2, personas, journeys, architecture, schema, API, security, licensing, acceptance criteria) + production engineering doc outline; keep curriculum and PRD separate.

## 8. Files
`lab/PREREG_delivery30_2026-12-27.md` · `lab/run_stage5.py` → `lab/results/stage5.json` · `lab/paper.py` · `lab/montecarlo.py` · `lab/tests/test_stage5.py` (12/12 total) · `lab/data_history/` (42 archive files) · `lab/results/paper_audit.jsonl`. Reproduce: `cd lab && python3 run_stage5.py && python3 -W ignore -m unittest discover -s tests`.
Unresolved carried: Bullsat ❓, PEAK ❓, ticket/credentials/performance verification — none block PRD.
