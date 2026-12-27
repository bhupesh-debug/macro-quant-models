# Stage 3 — ELI5-to-Expert Course: AI Quant Research Academy
## Stock Market Class / Course REA — original curriculum built on Stage 2 §10 sequence
**Date:** 27 Dec 2026 · **Stage:** 3 of 7 · Paper/educational only, not financial advice. Original material only; no proprietary/paid course content reproduced. Advertised-vs-verified discipline from Stage 1/2 carries through: PEAK = unverified label ❓, "Bullsat" = unverified product ❓ (automation taught as SEBI-compliant concept), return headlines = advertised-only 📣, never course promises.

## 0. Confirmed direction (user, 27 Dec 2026)
- **Both products:** AI Quant Research Academy (this course) + AI Quant Trading Lab (software, PRD in later stage). Shared infrastructure, separate deliverables.
- **Markets:** India (NSE/BSE) + USA (NYSE/NASDAQ). Every data lesson states both-market equivalent.
- **Data:** Hybrid — exchange files + public APIs + financial statements, each with source/as-of/coverage labels.
- **Level:** Beginner-to-professional (ELI5 → production).
- **Budget:** Free-first (₹0–1,000). Paid tools only as labelled optional upgrades, never prerequisites.
- **Foundation assets (user's own, reused as labs):** Top 1% Screener (Space + HTML), indian-market-tracker (bhavcopy/delivery/Darvas/patterns), fundamentals cache, MF NAV / indices GTT / sectorwise / F&O tabs.

## 1. The four levels
| Level | Name | Learner can… | Gate to next level |
|---|---|---|---|
| L1 | ELI5 | Explain every core concept in plain words with an analogy; read a price chart and a simple P&L | Foundations quiz ≥80% + evidence-ledger exercise |
| L2 | Intermediate | Use terminology/formulas correctly; compute ratios, EMA/RSI, returns/drawdown by hand and spreadsheet | Worked-example labs checked; planted-error exam (M1) passed |
| L3 | Professional | Build screens, statement models, backtests with India+USA costs; validate OOS/walk-forward; state where a strategy dies | Backtest + validation report reproduced by a second run |
| L4 | Expert / Production | Ship paper-trading + dashboard with data contracts, audit logs, kill-switch drills, SEBI/US compliance mapping | 30+ paper sessions logged; failure-drill runbook; capstone audit |

Levels are woven through modules, not separate courses: each module's early lessons are L1–L2, later lessons L3, capstone work L4. A beginner starts at Foundations; an experienced analyst tests out via module exams.

## 2. Standard lesson template (every lesson, all modules)
1. **Learning objectives** (measurable verbs) · 2. **ELI5 explanation** · 3. **Real-world analogy** · 4. **Professional explanation** · 5. **Terminology** · 6. **Math/tech foundations** (formula + intuition) · 7. **Worked example** (real data, dated) · 8. **Tool demonstration** · 9. **Step-by-step practical exercise** · 10. **Real-world case study** · 11. **Simulation / experiment** · 12. **Common mistakes** · 13. **Knowledge-check quiz** · 14. **Practical assignment** · 15. **Answer key** · 16. **Assessment rubric** · 17. **Further reading with citations**

Foundations (§4) and Module 1 (§5) below are written **fully** in this template as the quality bar. Remaining modules (§6–§13) are **detailed lesson plans**: lesson list, objectives, lab (using user's screener/tracker assets), assessment — each to be expanded to the full template in Stage 4 production, in sequence order.

## 3. Course map (Stage 2 §10 sequence)
| Block | Module | Lessons | Status in this document |
|---|---|---|---|
| 1 | Foundations: markets, statements, returns math, data literacy | F1–F6 (6) | **Full** |
| 2 | M1 AI research + verification (incl. prompt engineering) | 1.1–1.6 (6) | **Full** |
| 3 | M3 Financial statement analysis | 3.1–3.8 (8) | Detailed plan |
| 4 | M2 Stock screening (India+USA) | 2.1–2.7 (7) | Detailed plan |
| 5 | Technical signals + M5 TradingView/Pine prototyping | 5.1–5.7 (7) | Detailed plan |
| 6 | M4 Backtesting — own engine | 4.1–4.8 (8) | Detailed plan |
| 7 | Validation science (Stage 2 §9) — hard gate | V1–V8 (8) | Detailed plan |
| 8 | Paper trading → M6 compliant automation | 6.1–6.6 (6) | Detailed plan |
| 9 | M7 Dashboards | 7.1–7.6 (6) | Detailed plan |
| 10 | M8 Decision process + journal (capstone) | 8.1–8.6 (6) | Detailed plan |
| | **Total** | **68 lessons** (12 full + 56 planned) | |

**Pacing:** 3 lessons/week ≈ 23 weeks part-time; Foundations+M1 (12 lessons) = first month. Each module ends with a practical exam (Stage 2) — no exam pass, no next module. That gate discipline is the course's core difference from the advertised 3-hour format.

## 3A. Data & tools — India + USA, hybrid, free-first
| Need | India (free-first) | USA (free-first) | Honesty label required |
|---|---|---|---|
| EOD prices | NSE bhavcopy archives (UDiFF since Jul 2024 ✅), BSE bhavcopy | Stooq EOD, Nasdaq/NYSE public files where licensed | Source + date + adjustment status |
| Delivery/volume | NSE full bhavcopy (delivery qty) | No delivery concept; use volume + short interest (FINRA, delayed) | Missing delivery = no ★, never imputed |
| Fundamentals | Annual reports/XBRL (BSE/NSE filings), screener.in (robots-respecting, top-~25/sector partial) | SEC EDGAR (10-K/10-Q XBRL, free, primary) | As-of filing date; coverage % |
| Indices | NSE ind_close_all daily files | Index provider factsheets; ETF proxies (SPY/QQQ) labelled as proxies | Proxy ≠ index |
| MF / funds | AMFI NAVAll.txt (14,561 schemes in user's tab) | SEC filings; fund NAV public pages | NAV date per scheme |
| Options | NSE F&O bhavcopy (OI, PCR, max pain) | OCC volume/OI summaries (delayed) | Delayed/partial labelled |
| AI research | Claude/ChatGPT/Gemini/Perplexity free tiers + primary filings | Same + EDGAR full-text search | Cited ≠ verified ✅ |
| Code | Python/pandas/NumPy, SQLite→PostgreSQL, Streamlit/Plotly, Pine Script, git | Same stack | Versions pinned; one-command rerun |
| Costs model | STT/GST/stamp/DP/exchange (Stage 1 §A, Zerodha displayed) | Commission (often $0) + SEC/FINRA fees + spread/slippage | Cost schedule dated + sourced |

Licensing rules taught explicitly: NSE redistribution licensed, scraping prohibited in terms ✅; EDGAR public-domain filings; screener.in robots-respecting partial extraction; every dataset in a lab carries a data contract (source, licence, refresh, staleness, missing-data behaviour).

---

## 4. FOUNDATIONS — written fully (quality bar)

### F1. What a share is, and what a market does
1. **Objectives:** Define share, exchange, bid/ask, index; explain why prices move in one paragraph without prediction language.
2. **ELI5:** A company is a pizza cut into slices. Owning a share = owning one slice. The market is a bazaar where people shout prices for slices; the last agreed price is the market price.
3. **Analogy:** Sabzi mandi auction — price is whatever buyer and seller last agreed, not a fixed tag.
4. **Professional:** Equity = residual claim on cash flows after debt. Exchanges (NSE/BSE; NYSE/NASDAQ) match orders; market makers/liquidity providers quote bid/ask; indices (Nifty 50, S&P 500) are weighted baskets, not tradable directly (ETF/futures are proxies).
5. **Terminology:** Share, market cap, free float, bid/ask/spread, liquidity, index, ETF.
6. **Math:** Market cap = price × shares outstanding. Index level = Σ(price×float shares)/divisor.
7. **Worked example:** Nifty 50 CMP 25,280.4 on 24 Dec 2026 (user's indices tab) vs its GTT 26,360.04 — distance +4.27%: an index level is a computed number, not a price you paid.
8. **Tool demo:** Open Top 1% Screener indices tab; find CMP, 25-day low, GTT, distance for NIFTY and BANKNIFTY.
9. **Exercise:** Pick 5 Nifty stocks; compute market caps from screener sectorwise tab; rank; note which are index heavyweights.
10. **Case:** A stock rises 10% on tiny volume vs rises 2% on 5× volume — which move means more? (Liquidity context.)
11. **Simulation:** Paper auction game: 10 learners, one asset, private valuations — watch spread narrow as participants rise.
12. **Mistakes:** "Share price is cheap because it's ₹50" (price ≠ value); index up = my stock up; treating last price as guaranteed exit price.
13. **Quiz:** (a) Market cap formula? (b) Bid 100.0 ask 100.5 — spread? (c) Is Nifty 50 directly buyable?
14. **Assignment:** One-page note: three ways an Indian and a US investor each get index exposure, with costs.
15. **Answer key:** (a) price×shares (b) 0.5 (0.5%) (c) No — ETF/futures/index fund proxies.
16. **Rubric:** Definitions exact (40%), example numbers sourced+dated (30%), no prediction language (30%).
17. **References:** NSE/BSE investor education; SEC investor.gov; Stage 1 §A (NSE data).

### F2. Returns, compounding, and drawdown — the only math that keeps you alive
1. **Objectives:** Compute simple/log returns, CAGR, max drawdown; explain −50% needs +100%.
2. **ELI5:** Money grows like a snowball rolling downhill — each day's growth also grows. Falling into a pit is worse than climbing the same height.
3. **Analogy:** 1% better daily for a year = 37.8× (user's Zack short math, verified 1.01³⁶⁵≈37.78); 1% worse daily = 0.03×.
4. **Professional:** Arithmetic vs geometric mean (volatility drag σ²/2); CAGR annualises; drawdown measures peak-to-trough pain and recovery burden; risk-adjusted return (Sharpe/Sortino preview, full treatment V-block).
5. **Terminology:** Return, CAGR, volatility, drawdown, benchmark, excess return.
6. **Math:** r = Pₜ/Pₜ₋₁ − 1; CAGR = (End/Start)^(1/years) − 1; max DD = max over t of (peak−trough)/peak.
7. **Worked example:** ₹100 → ₹150 → ₹75: arithmetic avg of +50%/−50% = 0%, actual result −25%. CAGR over 2y = −13.4%.
8. **Tool demo:** Nifty 50 average-daily-movement sheet (user's Monday sheet): read 1-week vs 1-year average daily move; volatility is regime-dependent.
9. **Exercise:** From bhavcopy, compute 1y CAGR + max DD for one stock vs Nifty; present both numbers together, never CAGR alone.
10. **Case:** Two funds, same 12% CAGR, DD −10% vs −45% — which would a real investor survive holding?
11. **Simulation:** Coin-flip compounding game at 1% vs 10% risk per flip; ruin appears at high risk despite positive expectancy.
12. **Mistakes:** Quoting return without period/benchmark/drawdown (exactly the advertised-headline failure 📣 Stage 1 §B); averaging percentages.
13. **Quiz:** (a) −20% then +20% = ? (b) CAGR of doubling in 6y? (c) Why report DD beside CAGR?
14. **Assignment:** Rewrite an advertised "30%+ returns" claim into a compliant statement listing missing period/benchmark/DD/audit.
15. **Answer key:** (a) −4% (b) ≈12.2% (c) Same CAGR can hide unsurvivable path.
16. **Rubric:** Computations correct (50%), claim-rewrite completeness (50%).
17. **References:** CFA Institute bias/returns material (Stage 1 §A); Bailey & López de Prado (multiple testing preview).

### F3. The three financial statements as one system
1. **Objectives:** State what P&L, balance sheet, cash-flow each answer; reconcile PAT → CFO directionally.
2. **ELI5:** P&L = report card of the year. Balance sheet = photo of what you own/owe today. Cash flow = actual money in/out of the pocket.
3. **Analogy:** A shopkeeper who "sold" ₹10 lakh on credit: profit on paper, empty pocket.
4. **Professional:** Accrual accounting; Assets = Liabilities + Equity; CFO/CFI/CFF; working capital bridges profit and cash; consolidated vs standalone; India Ind AS / US GAAP labels differ, identities don't.
5. **Terminology:** Revenue, EBITDA, PAT/net income, equity, debt, CFO, capex, FCF.
6. **Math:** FCF = CFO − capex; CFO/PAT cash-conversion; accrual ratio = (PAT−CFO)/avg assets.
7. **Worked example:** Stage 2 M3 example — same PAT growth, Company A converts 95% to CFO, B 40% with receivables ballooning.
8. **Tool demo:** Screener.in company page + annual report PDF side by side; trace one number from screen to filing page.
9. **Exercise:** For one NSE + one US company (EDGAR 10-K), extract revenue/PAT/CFO/debt with page citations (M1 workflow preview).
10. **Case:** Profit up, CFO negative 3 years — list three innocent and three worrying explanations.
11. **Simulation:** Spreadsheet shop: sell on credit, delay collections — watch profit and cash diverge.
12. **Mistakes:** PAT = cash; ignoring notes (contingent liabilities, related parties); annualising one quarter.
13. **Quiz:** (a) Which statement is a snapshot? (b) FCF formula? (c) CFO/PAT <0.5 for years suggests?
14. **Assignment:** Two-company cash-conversion comparison, every number cited to filing page.
15. **Answer key:** (a) Balance sheet (b) CFO−capex (c) Accrual-heavy profits — investigate receivables/inventory.
16. **Rubric:** Citations complete (40%), reconciliation logic (40%), units correct ₹cr/$m (20%).
17. **References:** Company annual reports; SEC EDGAR; Stage 2 §3.

### F4. Price data: OHLCV, adjustments, bhavcopy, delivery
1. **Objectives:** Read OHLCV; explain split/bonus/dividend adjustment; describe bhavcopy (India) and EOD files (USA); define delivery %.
2. **ELI5:** Each day's candle is the day's story: where price opened, highest, lowest, where it closed, and how many shares changed hands.
3. **Analogy:** Weather record — high/low/close of temperature; adjusted series is like correcting old readings after the thermometer changed.
4. **Professional:** Corporate actions distort raw prices; adjusted series for returns, raw for traded levels; NSE UDiFF bhavcopy ✅ (legacy CSV discontinued Jul 2024), full bhavcopy adds delivery qty; US: no delivery, split/dividend adjustment via vendor factors; point-in-time vs restated data.
5. **Terminology:** OHLCV, adjusted close, corporate action, delivery %, circuit limit, UDiFF.
6. **Math:** Delivery % = delivery qty/traded qty; volume multiple = vol/avg vol(prev 5); user's ★ = CMP, volume, delivery each above prev-5-session averages.
7. **Worked example:** Dec 24 2026 session: ★28 of Nifty 500, delivery coverage 496/500; Dec 25 holiday duplicate bhavcopy (byte-identical) — why the screener now guards duplicates.
8. **Tool demo:** Download one bhavcopy; find a ★ stock; verify its three ★ conditions by hand from prior 5 sessions.
9. **Exercise:** Hand-verify ★ for 3 stocks; find one missing-delivery stock and state correct handling (no star, never impute).
10. **Case:** Stock "falls 50%" overnight — split 1:2, not a crash; unadjusted backtest would book a fake loss.
11. **Simulation:** Inject a split + a missing day into a price series; learner's return calc must survive both.
12. **Mistakes:** Mixing adjusted/raw; treating holiday-duplicate file as new session; scraping against terms ✅.
13. **Quiz:** (a) Why adjust? (b) Delivery % meaning? (c) Missing data default in this course?
14. **Assignment:** Data contract for one dataset: source, licence, refresh, fields, missing-data rule.
15. **Answer key:** (a) Comparable returns across actions (b) Shares actually delivered vs traded (c) Flag/neutral, never fabricate.
16. **Rubric:** Hand-verification exact (50%), data contract complete (50%).
17. **References:** NSE All Reports + UDiFF circular (Stage 1 §A); Stooq/EDGAR docs.

### F5. Orders, costs, and why gross ≠ net (India + USA)
1. **Objectives:** Distinguish market/limit/SL orders; compute round-trip cost for one India delivery, one India intraday, one US trade.
2. **ELI5:** Buying/selling has a toll booth. Small tolls, paid often, eat the whole journey.
3. **Analogy:** Taxi fare + tolls + GST on tolls — meter price isn't trip price.
4. **Professional:** India: STT delivery 0.1% both sides, intraday 0.025% sell, options 0.15% sell premium; exchange txn, GST 18% on charges, SEBI ₹10/cr, stamp, DP ₹15.34/scrip (Stage 1 §A, Zerodha displayed — re-verify at use). USA: $0 commission common, SEC/FINRA sell fees, spread is the real cost. Slippage both markets.
5. **Terminology:** STT, DP charge, spread, slippage, circuit, T+1 settlement.
6. **Math:** Round-trip cost % = Σ charges / turnover; breakeven move = cost% + slippage%.
7. **Worked example:** ₹1,00,000 delivery round trip ≈ STT ₹200 + stamp ₹15 + DP ₹15.34 + small charges ≈ 0.23% before slippage; same capital intraday 20×/month → cost drag annualises into double digits if edge is thin.
8. **Tool demo:** Broker charges calculator (Zerodha) + a US broker fee page; screenshot with date.
9. **Exercise:** Cost table for 3 trade types × 2 markets; state breakeven move each.
10. **Case:** Strategy gross +18%/yr, 300 trades/yr — net after India intraday costs?
11. **Simulation:** Add cost toggle to a toy EMA backtest; watch equity curve separate.
12. **Mistakes:** Backtesting gross; forgetting DP per scrip; assuming US $0 commission = $0 cost (spread).
13. **Quiz:** (a) STT delivery both sides? (b) Biggest hidden US cost? (c) Why costs scale with turnover?
14. **Assignment:** Personal cost schedule document, dated + sourced, to be reused in M4 engine.
15. **Answer key:** (a) 0.1% buy + 0.1% sell (b) Bid-ask spread/slippage (c) Charges are per-trade %.
16. **Rubric:** Arithmetic (50%), sources dated (25%), breakeven logic (25%).
17. **References:** Zerodha charges (Stage 1 §A); SEC/FINRA fee pages; broker docs.

### F6. Evidence discipline: claims, sources, and the ledger
1. **Objectives:** Classify any market claim as verified/advertised/third-party/inference/unknown; maintain an evidence ledger.
2. **ELI5:** Before believing a story, ask: who said it, how do they know, can I check?
3. **Analogy:** Courtroom — advertisement is a lawyer's speech, registry filing is evidence.
4. **Professional:** Primary > secondary > marketing; registration ≠ performance (SEBI RA verified, returns advertised 📣 Stage 1); AI citations are leads, not proof ✅; base rates before anecdotes; survivorship in testimonials.
5. **Terminology:** Primary source, as-of date, benchmark, audit, PaRRVA (SEBI performance verification concept), conflict of interest.
6. **Math:** Base-rate check: if 65,000 attendees 📣 and 7,662 reviews (Trustpilot aggregate, Stage 1 §C), review rate ≈12% — selection effects apply.
7. **Worked example:** Stage 1 ledger itself: "GENERATE 30%+ RETURNS" 📣 vs SEBI registry entry ✅ — same provider, different evidence classes.
8. **Tool demo:** Open SEBI registry entry INH000022950; read what it does and does not certify.
9. **Exercise:** Classify 10 supplied claims into the 5 classes with source + date each.
10. **Case:** Refund FAQ vs policy conflict (Stage 1 §D) — what does a careful buyer do? (Written clarification before payment.)
11. **Simulation:** Two learners argue opposite sides of a claim using only ledger entries; class judges evidence quality.
12. **Mistakes:** Screenshot = proof; follower count = competence; disclaimer ignored because headline is exciting.
13. **Quiz:** (a) Five classes? (b) Registration certifies returns? (c) AI citation status?
14. **Assignment:** Personal evidence ledger started; 10 entries minimum, reused all course.
15. **Answer key:** (a) Verified/advertised/third-party/inference/unknown (b) No (c) Lead, verify original.
16. **Rubric:** Classification accuracy (60%), source quality (40%).
17. **References:** Stage 1 ledger; SEBI registry; CFA bias article (Stage 1 §A).

**Foundations gate exam:** 30-question quiz (F1–F6) ≥80% + evidence ledger (10 entries) + hand-verified ★ exercise. Pass → Module 1.

---

## 5. MODULE 1 — AI Research + Verification (incl. prompt engineering) — written fully
> Advertised vs Verified (Stage 2 §1): 📣 AI research workflow/templates agenda-only. ✅ Claude/ChatGPT/Gemini/Perplexity web search + citations + file analysis exist; ✅ vendors warn citations hallucinate/incomplete; ChatGPT sandbox Python has no external API; Perplexity partial extraction; Gemini overflow misses details (Stage 1 §A/§B). Professional skill taught here = **verification**, prompting is the easy half.

### 1.1 What AI research tools actually do (and don't)
1. **Objectives:** Describe LLM research pipeline (retrieve → summarise → cite); list 4 failure modes with examples.
2. **ELI5:** AI is a very fast librarian who sometimes invents book titles. Fast is useful; invented is dangerous.
3. **Analogy:** Intern with perfect English and no accountability — every number gets checked.
4. **Professional:** Retrieval-augmented generation; training-data cutoff vs live search; citation attachment ≠ citation support; file extraction limits (25–100MB, partial) ✅; sandbox code has no external API ✅ — data must be supplied.
5. **Terminology:** Hallucination, grounding, context window, cutoff, extraction.
6. **Math:** None intrinsic; error-rate intuition — if each of 20 extracted numbers is 95% likely right, all-correct probability ≈36%.
7. **Worked example:** Ask any AI tool for a company's CFO/PAT with citation; open citation; check number, year, units (₹ lakh vs crore; $m vs $bn).
8. **Tool demo:** Same question in Claude + Perplexity + ChatGPT; diff answers and citations live.
9. **Exercise:** 5 factual questions, 2 tools each; log agreement/disagreement + which citation actually supports the claim.
10. **Case:** AI brief cites a real annual report but wrong year's PAT — plausible, formatted, false.
11. **Simulation:** Planted-error brief (Module 1 exam format) at low difficulty; find 1 of 3 errors.
12. **Mistakes:** Cited = verified; asking verdicts ("should I buy?"); no as-of date in prompt.
13. **Quiz:** (a) Four failure modes? (b) Sandbox API limit? (c) All-correct probability logic?
14. **Assignment:** Tool-comparison table for own use: search, files, code, citations, free-tier limits, dated.
15. **Answer key:** (a) Hallucinated citation/number, stale data, partial extraction, unit/year mixup (b) No external API — supply data (c) 0.95²⁰≈0.36.
16. **Rubric:** Failure modes evidenced from own exercise (60%), table dated/sourced (40%).
17. **References:** Anthropic/OpenAI/Perplexity/Gemini help pages (Stage 1 §A).

### 1.2 The prompt pattern: Role + Task + Source + Schema + Verification
1. **Objectives:** Write prompts that force extraction-before-interpretation, page citations, missing-data flags.
2. **ELI5:** Give the librarian a form to fill, not a blank page — forms are checkable.
3. **Analogy:** Lab report template: observation, measurement, conclusion — in that order.
4. **Professional:** Schema-shaped output (table/JSON), source constraint ("only from attached filing; say NOT DISCLOSED otherwise"), units + period mandatory, fact/interpretation separation, self-check step ("recompute margin from extracted inputs").
5. **Terminology:** Schema, grounding constraint, extraction vs inference, prompt library/versioning.
6. **Math:** Derived-field checks: margin = EBITDA/revenue recomputed from extracted inputs must match extracted margin ±rounding.
7. **Worked example:** Annual-report extraction prompt → revenue/EBITDA/PAT/CFO/debt with page numbers → recompute EBITDA margin + CFO/PAT in sheet → mismatch hunt.
8. **Tool demo:** Weak prompt ("analyse this company") vs pattern prompt, same filing; compare checkability.
9. **Exercise:** Write pattern prompt for earnings-call summary: guidance, capex, risks — each with quote + timestamp/page.
10. **Case:** Prompt without units returns PAT "4,500" — lakh or crore? Schema prevents the ambiguity.
11. **Simulation:** Swap prompts with a partner; run on unseen filing; grade output checkability, not eloquence.
12. **Mistakes:** Role-play flattery ("act as genius investor"); asking for target price; no missing-data instruction → invention fills gaps.
13. **Quiz:** (a) Five pattern parts? (b) Why extraction before interpretation? (c) Missing-data instruction wording?
14. **Assignment:** Prompt library v1 in git: 5 prompts (filing extract, earnings summary, thesis/anti-thesis, ratio audit, news triage), each with schema + verification step.
15. **Answer key:** (a) Role/Task/Source/Schema/Verification (b) Interpretation contaminates extraction (c) "Say NOT DISCLOSED; do not estimate."
16. **Rubric:** Schema completeness (40%), verification step real (40%), versioned in git (20%).
17. **References:** Claude web-search docs; Stage 2 §1 workflow.

### 1.3 Primary documents: filings first (India + USA)
1. **Objectives:** Locate annual report, quarterly filing, concall transcript (India) and 10-K/10-Q/8-K (USA) without AI intermediaries.
2. **ELI5:** Read the original letter, not someone's summary of the letter.
3. **Analogy:** Court transcript vs news report of the trial.
4. **Professional:** BSE/NSE announcements + annual reports; SEBI LODR filings; SEC EDGAR full-text + XBRL company facts; filing date = information-available date (point-in-time discipline, V-block preview); restatements.
5. **Terminology:** Annual report, XBRL, 10-K/10-Q/8-K, concall, as-filed vs restated.
6. **Math:** Filing lag: quarter-end → filing date gap = period where fundamentals were NOT knowable.
7. **Worked example:** One NSE company: results announcement date vs quarter-end; one US company: 10-K filing date vs fiscal year-end. Both gaps measured.
8. **Tool demo:** EDGAR full-text search + BSE announcements page; download, page-number, archive with date in filename.
9. **Exercise:** Build source pack for one company each market: latest annual + quarterly + transcript, ledger entries for each.
10. **Case:** Screen using Q3 results in a January backtest when filing was February — look-ahead in the wild.
11. **Simulation:** Timeline game: cards of events/filings; order by knowable date, not event date.
12. **Mistakes:** AI summary as source; undated screenshots; consolidated/standalone mixup.
13. **Quiz:** (a) Knowable date rule? (b) EDGAR form for annual? (c) XBRL benefit?
14. **Assignment:** Source-pack + ledger update; every later module cites from packs like this.
15. **Answer key:** (a) Filing/publication date (b) 10-K (c) Machine-readable tagged numbers.
16. **Rubric:** Correct documents (50%), dates recorded (50%).
17. **References:** BSE/NSE filing pages; SEC EDGAR; Stage 1 §A.

### 1.4 Numeric verification: recompute, cross-check, unit-audit
1. **Objectives:** Independently recompute 3 numbers per AI output; audit units, periods, denominators.
2. **ELI5:** Count your change at the counter, every time, politely.
3. **Analogy:** Pilot checklist — trust is built by checking, not by skipping.
4. **Professional:** Ratio denominator definitions (avg vs closing equity; EBIT vs EBITDA in ROCE); lakh/crore, million/billion; consolidated vs standalone; one-offs in PAT; cross-source check screener vs filing vs XBRL.
6. **Terminology:** Denominator, one-off/exceptional item, restatement, rounding tolerance.
7. **Math:** Tolerance rule: recomputed vs extracted within 0.5% or explain; ROE DuPont identity must multiply back.
8. **Worked example:** AI extracts ROE 18%; recompute PAT/avg equity from filing = 14.2% (closing equity was used) — definition error found.
9. **Tool demo:** Spreadsheet audit sheet: extracted | recomputed | diff | verdict, formulas visible.
10. **Case:** Debt figure excludes current maturities — leverage understated by design of extraction prompt; fix schema.
11. **Simulation:** Speed audit: 10 numbers, 10 minutes, spreadsheet only.
12. **Mistakes:** Checking only numbers that look wrong; accepting ratio without inputs; tolerance so wide nothing fails.
13. **Quiz:** (a) Three audit dimensions? (b) DuPont identity? (c) Tolerance rule?
14. **Assignment:** Audit one full AI company brief; error log with severity; prompt schema patched for each error class.
15. **Answer key:** (a) Units/period/denominator (b) Margin×turnover×leverage=ROE (c) ≤0.5% or explained.
16. **Rubric:** Errors found/planted (60%), schema patches (40%).
17. **References:** Stage 2 §1/§3 formulas; filing notes.

### 1.5 Thesis / anti-thesis with sources; AI as devil's advocate
1. **Objectives:** Produce sourced thesis + anti-thesis + kill criteria; separate fact from interpretation in writing.
2. **ELI5:** Argue both sides before choosing — like debating yourself honestly.
3. **Analogy:** Lawyer must know the other side's best argument.
4. **Professional:** Base rates, variant perception, what-would-change-my-mind; AI generates counterarguments + source leads; human verifies each; no personalised advice — educational framing, SEBI RA boundary ✅.
5. **Terminology:** Thesis, anti-thesis, kill criteria, variant perception, base rate.
6. **Math:** Expectancy framing: P(right)×gain vs P(wrong)×loss — confidence stated as range, never point certainty.
7. **Worked example:** Bull case (margin expansion, cited) vs bear case (receivables, cited) for same company; kill criteria: CFO/PAT <0.6 two years.
8. **Tool demo:** Devil's-advocate prompt with source constraint; verify its 3 strongest claims in filings.
9. **Exercise:** Thesis/anti-thesis pair for watchlist stock from screener ★ list; every claim ledger-linked.
10. **Case:** AI anti-thesis invents a regulatory action — citation check kills it; lesson logged.
11. **Simulation:** Debate: two learners, same source pack, opposite theses; judge scores evidence, not outcome.
12. **Mistakes:** Anti-thesis as strawman; kill criteria vague ("if business worsens"); AI confidence = probability.
13. **Quiz:** (a) Kill criteria must be? (b) Fact/interpretation separation method? (c) Advice boundary?
14. **Assignment:** One-page thesis memo, template reused in M8 journal.
15. **Answer key:** (a) Observable + dated (b) Labelled sections + citations (c) Educational only; personalised advice needs registered adviser.
16. **Rubric:** Both sides sourced (50%), kill criteria observable (50%).
17. **References:** Stage 2 §8; SEBI RA framework (Stage 1 §A).

### 1.6 Research assistant project + Module 1 exam
1. **Objectives:** Ship cited research assistant v1; pass planted-error exam.
2. **ELI5:** Build your librarian's desk: forms, checklist, and a bell for errors.
3. **Analogy:** Assembly line with quality inspector at the end — inspector is you.
4. **Professional:** Pipeline: ticker → source pack → pattern prompts → extraction table → recomputation audit → 1-page brief (fact/interpretation separated) → ledger entries. Free-first: chat tools + spreadsheet/Python; API optional later.
5. **Terminology:** Pipeline, audit gate, brief, ledger.
6. **Math:** Quality metric: % numbers passing recomputation; citation-support rate on sample.
7. **Worked example:** End-to-end run on one NSE + one US ticker; briefs compared for filing-format differences.
8. **Tool demo:** Prompt library from 1.2 executed as checklist; audit sheet from 1.4 attached.
9. **Exercise:** Run pipeline on unseen ticker in 60 minutes.
10. **Case:** Assistant flags NOT DISCLOSED for segment margin — correct refusal beats invented precision.
11. **Simulation:** Exam conditions: AI brief with 3 planted errors (wrong unit, stale year, invented ratio) — Stage 2 §1 exam.
12. **Mistakes:** Automating before manual audit works; brief without as-of date; ledger skipped when busy.
13. **Quiz:** (a) Pipeline stages? (b) Quality metrics? (c) Refusal value?
14. **Assignment:** Assistant v1 + two briefs (India+USA) + error log; git-committed.
15. **Answer key:** (a) Pack→prompt→extract→audit→brief→ledger (b) Recompute pass %, citation-support % (c) Honest unknown > false precision.
16. **Rubric:** Exam 3/3 errors found+corrected with sources (50%), briefs cited+audited (50%).
17. **References:** Stage 1 §A tool limits; Stage 2 §1.

**Module 1 gate:** Planted-error exam 3/3 in 30 min + assistant v1 shipped. This verification habit is prerequisite for every later module.

---

## 6. MODULE 3 — Financial Statement Analysis (8 lessons, detailed plan)
> PEAK ❓ name-only (Stage 1 §B); taught directly, original material. Banks/NBFCs get sector template (NIM/GNPA/credit cost); US GAAP vs Ind AS differences flagged per lesson.
| Lesson | Objectives (learner can…) | Lab (user assets) | Assessment |
|---|---|---|---|
| 3.1 Three statements reconciled | Trace PAT→CFO bridge; spot working-capital absorption | Screener.in vs annual report trace (F3 method) | Bridge worksheet checked |
| 3.2 Common-size + trend (5–10y) | Build % -of-sales P&L, balance-sheet structure | Fundamentals cache export → sheet | Trend memo, 3 observations sourced |
| 3.3 Margins & returns | EBITDA/PAT margin, ROE/ROCE, DuPont decomposition | Sectorwise tab: compare ROCE within Finance sector (partial top-25 labelled) | DuPont identity multiplies back |
| 3.4 Leverage & coverage | Debt/equity, net debt/EBITDA, interest cover; debt maturity reading | Filing notes extraction (M1 prompts) | Leverage verdict with citations |
| 3.5 Cash quality & red flags | CFO/PAT, accruals, receivables/inventory vs sales, capitalised costs, auditor remarks | Two-company A/B case (Stage 2 §3) on real filings | 3 red flags or clean bill, evidenced |
| 3.6 Working capital & capex | WC days, capex vs depreciation, maintenance vs growth capex | Cash-flow statement lab, India+US pair | FCF bridge |
| 3.7 Valuation I: multiples & comps | PE/EV-EBITDA/P-B with cycle + sector context; comps table | Sectorwise derived P/E÷growth columns audited (user formula verified Dec 26) | Comps table, outliers explained |
| 3.8 Valuation II: DCF + sensitivity | FCF forecast, WACC intuition, terminal value share, sensitivity grid | Spreadsheet DCF; TV>80% warning drill | Valuation range + assumptions; no point target |
**Module project:** Fundamental engine v1 (statements→ratios→quality score, missing=neutral, inputs cited). **Exam (Stage 2 §3):** unseen annual report, 90 min, ratios + 3 red flags + valuation range, AI allowed, citations mandatory.

## 7. MODULE 2 — Stock Screening, India + USA (7 lessons, detailed plan)
| Lesson | Objectives | Lab (user assets) | Assessment |
|---|---|---|---|
| 2.1 Universe & point-in-time discipline | Freeze universe + as-of; membership history; survivorship defined | Nifty 500 universe file; Dec 24 ★28 baseline reproduced | Universe audit |
| 2.2 Factors I: fundamental | PE/ROE/ROCE/debt/growth as screen inputs with as-of filing dates | Fundamentals cache coverage report (margin/growth 99%, ROE 96%, earnings dates 51% — no flag ≠ no results) | Coverage honesty check |
| 2.3 Factors II: technical/liquidity | EMA stack, RSI, volume/delivery multiples, Darvas, CPR/NCPR | Top 1% Screener factor teardown: ★, capped multiples 3×, ⚠ extreme-print (>5× vol, <10% delivery, −8) | Factor definitions written from code |
| 2.4 Ranking & scoring | Percentile/z-score, sector-relative ranks, published weights Σw=1 | Rebuild score for 20 stocks in sheet; compare screener output | Score replication ±rounding |
| 2.5 Quality gates & reason codes | Missing=neutral, earnings-soon flag, extreme-print caution-not-veto | Dec 26 fix case: JUBLINGREA #1→#7 (HTML) vs still #1 ⚠ (Space) — discuss | Gate design memo |
| 2.6 USA screen equivalent | EDGAR fundamentals + Stooq prices; no delivery → volume/short-interest substitutes labelled | S&P 500 mini-screen, 50 stocks, same factor schema | Cross-market schema diff |
| 2.7 Screen-as-strategy honesty | Screen output = candidates, not signals; backtest preview (M4/V gate) | Freeze today's screen; diary-check in 4 weeks (no peeking edits) | Frozen snapshot committed |
**Module project:** Screener v2 spec (configurable factors/weights, reason codes, CSV export) — built in Stage 4/Lab. **Exam (Stage 2 §2):** diagnose survivorship-biased screen from membership data.

## 8. TECHNICAL SIGNALS + MODULE 5 — TradingView/Pine Prototyping (7 lessons, detailed plan)
> Emulator defaults flatter ✅ (zero commission/slippage, guaranteed limit fill, intrabar assumption, 9,000-trade truncation — Stage 1 §A). Every screenshot in this module carries a properties sheet.
| Lesson | Objectives | Lab | Assessment |
|---|---|---|---|
| 5.1 OHLC, timeframes, EMA/RSI/ATR | Compute EMA α=2/(N+1), RSI, ATR; state lag honestly | Hand-compute EMA20 on 30 closes; verify vs chart | Numeric check |
| 5.2 Darvas box + CPR/NCPR | Box from prior 60 sessions (user tracker logic); narrow CPR meaning | Tracker Darvas states Dec 24: In Box 438/Breakdown 59/Breakout 3 | State classification exercise |
| 5.3 Chart patterns — deterministic, weak evidence | Swing-pivot detection ≠ AI; backtest humility (user patterns: Double Top best median +1.99%/62.7%, bullish mostly negative) | Patterns tab cards vs confluence with ★/Darvas | Evidence-grade memo |
| 5.4 Pine I: indicators | Series, ta.*, plot signals, no repainting | EMA/RSI indicator script | Code review |
| 5.5 Pine II: strategies + properties | Entries/exits, commission/slippage/pyramiding/calc-on-close set explicitly | EMA-cross defaults vs realistic properties — equity curves compared | Properties sheet attached |
| 5.6 Repainting & lookahead in Pine | request.security traps, barstate, deep backtest/bar magnifier limits | Fix planted repainting script | Exam (Stage 2 §5) part 1 |
| 5.7 Pine → Python replication | Export trade list; replicate headline metrics in own engine preview | Trade-list diff report | Replication tolerance stated |
**Module project:** Pine pack (EMA cross, RSI mean-reversion, Darvas breakout) + Python replication notes. **Exam:** fix repaint + zero-cost strategy; explain return effects.

## 9. MODULE 4 — Backtesting, Own Engine (8 lessons, detailed plan)
| Lesson | Objectives | Lab | Assessment |
|---|---|---|---|
| 4.1 Rules before results | Hypothesis + entry/exit/sizing written pre-data | Strategy spec template; EMA20/50 spec | Spec frozen + dated |
| 4.2 Data audit | Adjustments, gaps, survivorship, duplicate-session guard | Bhavcopy cache audit incl. Dec 25 duplicate case | Audit report |
| 4.3 Signal/execution timing | Signal close t → execute t+1; no same-bar fill | Truncation leak test introduced | Leak test passes |
| 4.4 India + USA cost models | STT/GST/stamp/DP vs SEC/FINRA/spread; slippage model | F5 cost schedule wired into engine | Cost-on/off curves |
| 4.5 Metrics that matter | CAGR, max DD, Sharpe, Sortino, Calmar, profit factor, expectancy, turnover | Metric sheet vs benchmark (Nifty/S&P buy-hold) | Full sheet, no CAGR-only |
| 4.6 Parameter sensitivity | ±20% perturbation; cliff = overfit | EMA lengths grid, heatmap read | Sensitivity verdict |
| 4.7 Portfolio-level backtest | Multi-stock, position limits, cash drag, corporate actions | ★-screen portfolio simulation (paper rules) | Equity + DD + trade log |
| 4.8 Reproducibility | Versioned code + frozen snapshot + trial log; one-command rerun | Rerun partner's backtest from repo alone | Bit-identical headline metrics |
**Module project:** Backtesting engine v1 (Python/pandas, India+USA costs, trade log, equity/DD charts). **Exam (Stage 2 §4):** find planted leak in glowing report; quantify return it explains. AI-generated code must be read + explained line-by-line in viva.

## 10. VALIDATION SCIENCE — hard gate (8 lessons, detailed plan)
> Stage 2 §9 layer. No paper/automation claim passes without this block. Each lesson ends with a test artefact, not just theory.
| Lesson | Objectives | Lab / artefact | Assessment |
|---|---|---|---|
| V1 Look-ahead & leakage | Point-in-time joins; filing-date rule | Truncation test on own engine | Signals unchanged under truncation |
| V2 Survivorship & universe history | Delisted/membership handling India+USA | Membership audit (2.1 extended) | Bias quantified |
| V3 Overfitting & multiple testing | Trial counting; deflated Sharpe intuition (Bailey & López de Prado ✅) | Trial log retrofitted to M4 work | Hurdle recomputed |
| V4 Walk-forward | ≥4 folds, params frozen per fold | EMA strategy walk-forward | Fold table + verdict |
| V5 Out-of-sample discipline | Locked test set, touched once, access log | Seal test period in repo | Log integrity |
| V6 Regime analysis | Bull/sideways/bear splits; where strategy dies | Regime table 2015–2025 (India+USA) | Kill criteria written |
| V7 Monte Carlo & sizing | Trade-sequence shuffle; risk-of-ruin vs risk/trade | 1% vs 10% risk simulation (M8 preview) | Ruin probabilities reported |
| V8 Validation report | Full metric sheet + limitations + reproducibility pack | Capstone-style report on one strategy | Peer reproduction |
**Gate exam:** Validation report reproduced by second learner from repo + frozen data; discrepancies explained. Fail = repeat block, no exceptions — this is the anti-marketing gate.

## 11. PAPER TRADING → MODULE 6 — Compliant Automation (6 lessons, detailed plan)
> "Bullsat" ❓ unverified (Stage 1 §C/§D); taught as concept under SEBI retail-algo framework ✅ (broker principal, tagging, static IP, OAuth+2FA, empanelment, kill-switch, black-box ⇒ RA + research report). USA: broker API terms, pattern-day-trader/margin rules awareness. Live capital = separate approval, outside course completion.
| Lesson | Objectives | Lab | Assessment |
|---|---|---|---|
| 6.1 Paper engine design | Virtual capital, next-open fills + slippage model, audit log | Replay bhavcopy day-by-day (Darvas strategy) | Paper vs model fill gap |
| 6.2 Risk limits in code | Per-trade/day loss kill-switch, max positions, price sanity bands | Limit breach drill (simulated) | Kill-switch fires correctly |
| 6.3 Orders & reconciliation | Idempotency, broker-state reconciliation, duplicate protection | Fault-injection: duplicate/stale/disconnect | Runbook actions ordered |
| 6.4 Alerts & scheduling | Threshold alerts not noise; scheduler reliability; robots/rate-limit respect | Screener refresh schedule audit (weekday evenings IST) | Alert precision review |
| 6.5 Compliance mapping | SEBI algo checklist; US broker/API rules; RA boundary for black-box | Compliance checklist for own paper system | Checklist complete + gaps named |
| 6.6 30-session paper campaign | Daily report, adherence %, realised slippage/costs | 30+ sessions logged (release gate) | Campaign report vs backtest |
**Module project:** Paper-trading engine + audit log + daily report. **Exam (Stage 2 §6):** tabletop failure drill — feed freezes, open position, write runbook.

## 12. MODULE 7 — Dashboards (6 lessons, detailed plan)
> Teach from user's working dashboards; beauty ≠ validity. Every panel: source + as-of + coverage.
| Lesson | Objectives | Lab (user assets) | Assessment |
|---|---|---|---|
| 7.1 Data contracts | Source/refresh/staleness/missing behaviour per panel | Contract sheet for screener tabs | Contract review |
| 7.2 Breadth & sectors | % above 200DMA, sector ranks, partial-data labels | Sectorwise tab (top-~25/sector partial) audit | Partial labelled correctly |
| 7.3 Watchlist & triggers | Distance-to-trigger ranking > Yes/No labels | Indices GTT: 53/54 Yes → 10 within 2% (NI15 +0.01%, IT +1.40%) | Ranking redesign |
| 7.4 Portfolio & risk panels | Weights, beta, DD, concentration | Paper portfolio panel (6.6 data) | Risk read-out |
| 7.5 Options & MF panels | PCR/max-pain (F&O bhavcopy), MF NAV search (AMFI 14,561) | F&O + MF tabs teardown | Number traceability |
| 7.6 Stale-data alarms & audit | Coverage badges, stale alarms, snapshot reproducibility | Planted stale panel hunt | Exam (Stage 2 §7) |
**Module project:** Quant dashboard v1 spec merging screener+indices+MF+F&O+paper P&L. **Exam:** list every untrustworthy number in a screenshot + why.

## 13. MODULE 8 — Decision Process + Journal, Capstone (6 lessons, detailed plan)
| Lesson | Objectives | Lab | Assessment |
|---|---|---|---|
| 8.1 Thesis & invalidation | Written thesis + observable kill criteria pre-entry | M1.5 memo format on paper positions | Memo audit |
| 8.2 Position sizing | Risk-based sizing; fractional Kelly; drawdown asymmetry | Monte Carlo sizing (V7 extended) | Sizing policy written |
| 8.3 Journal schema | Decision quality vs outcome separated; adherence % | Journal over 30-session paper record | Adherence computed |
| 8.4 Process audit | Realised expectancy, cost drag, slippage vs model | Monthly audit template run once | Audit report |
| 8.5 Benchmark & opportunity cost | Index-fund alternative always priced; CAGR/DD/Sharpe vs benchmark | Own results vs Nifty/S&P total return | Benchmark-relative sheet |
| 8.6 Capstone | End-to-end: research→screen→backtest→validate→paper→dashboard→audit, India or USA | Full pipeline on one strategy, repo + report | Viva + peer reproduction |
**Exam (Stage 2 §8):** audit sample journal — separate good-process/bad-outcome from bad-process/good-outcome. **Course completion:** capstone + validation gate + 30 paper sessions. Certificate states skills demonstrated, never returns promised.

## 14. Assessment system (whole course)
- **Per lesson:** quiz (template §13) + assignment (§14) with rubric (§16); answer keys held by instructor/repo-private until submission.
- **Per module:** practical exam (Stage 2) — pass required to proceed; retakes with new unseen material.
- **Hard gates:** Foundations exam → M1 planted-error 3/3 → Validation block peer-reproduction → 30 paper sessions → capstone viva.
- **Grading weights (capstone):** evidence/citations 25%, validation rigour 30%, reproducibility 20%, risk/process 15%, communication 10%. Returns achieved: **0%** — grading profit would teach gambling.
- **Integrity:** AI use allowed everywhere, disclosed; code viva required; planted-error exams throughout; trial logs mandatory (undisclosed trials = fail).

## 15. What is full vs planned — and Stage 4 recommendation
**Full (quality bar):** Foundations F1–F6 + Module 1 (1.1–1.6) = **12 lessons** in complete 17-part template, with quizzes, answer keys, rubrics.
**Detailed plans:** M3 (8), M2 (7), Technical/Pine (7), M4 (8), Validation (8), Paper/Automation (6), Dashboards (6), Decision/Capstone (6) = **56 lessons** with objectives, labs on user's screener/tracker assets, assessments, module projects/exams.
**Total course:** 68 lessons, 10 blocks, ~23 weeks at 3/week.
**Unresolved carried:** Bullsat identity ❓, PEAK rules ❓, ticket/contract terms, credential/performance verification — none block Stage 4; automation/statement modules already designed around the unknowns.
**Stage 4 recommendation:** Practical labs & projects build-out — expand M3+M2 lesson plans to full template, build Lab components in dependency order (data contracts → fundamental engine → screener v2 → backtest engine → validation harness), ≥5 progressive projects + 10 experiments (spec Phase 5) with hypothesis/train/validate/test/costs/metrics, reusing Top 1% Screener/tracker as reference implementations. PRD (Stage 6/7 in universal protocol) after labs prove the components.
