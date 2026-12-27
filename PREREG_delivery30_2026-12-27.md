# Pre-registration — delivery% ≥ 30 gate (Stage 5, 27 Dec 2026)
Written BEFORE fetching or looking at any pre-December data. Screener unchanged regardless of outcome; any screener change needs a separate user decision.

## Hypothesis (formed on discovery sample, NOT confirmatory)
Discovery: 19 sessions 30 Nov–24 Dec 2026, ★ top-20 excl. extreme: baseline −2.02%/trade vs +delivery≥30 −0.50%, win 31%→38%, better both halves. Several variants/thresholds were tried there, so that sample cannot confirm anything.
H1: On untouched earlier data, adding delivery% ≥ 30 gate (signal-day DELIV_PER) to ★ top-20 excl. extreme improves mean net return/trade vs same basket without gate.
H0: no improvement (diff ≤ 0).

## Frozen rules (no tuning after seeing test data)
- Universe: today's Nifty 500 file (survivorship-biased, labelled; same as Stage 4).
- Signal: ★ = close, volume, delivery qty each above prev-5-session averages; score = capped multiples (lab/screener.py unchanged); exclude ⚠ extreme (>5× vol, <10% delivery); rank by score desc.
- Baseline: top 20. Gated: filter delivery% ≥ 30 first, then top 20 (fewer if <20 qualify — no backfill).
- Execution: signal close D → enter close D+1, exit 5 sessions after entry close. India costs as lab/backtest.py (round-trip 0.323% incl. 5bps/side slippage).
- Test window: sessions fetched from NSE Full Bhavcopy archives strictly BEFORE 30 Nov 2026 (target Oct–Nov 2026), polite sequential fetch, holidays skipped. Discovery window excluded from confirmatory stats.
- Primary metric: mean net/trade diff (gated − baseline). Secondary: median, win rate, profit factor, trades, per-fold (chronological thirds = walk-forward reporting, params frozen — nothing fitted), both halves.
- Inference: (a) date-block bootstrap of diff (resample signal dates, 2000 draws, seed 7) 95% CI; (b) within-date label permutation: shuffle delivery% among that date's ★ excl-extreme candidates, rebuild gated basket, 500 draws — p = share with diff ≥ observed.
- Decision rule stated now: call it "supported" only if diff > 0 AND bootstrap CI lower bound > −0.2% AND permutation p < 0.10 AND gated ≥ baseline in ≥2 of 3 folds. Otherwise "not supported / inconclusive" — reported either way. Even if supported: paper only, no screener change without user approval, longer multi-regime history still required.
- Multiple-testing note: threshold 30 chosen from discovery sensitivity curve; this test counts as ONE pre-registered trial on new data.
