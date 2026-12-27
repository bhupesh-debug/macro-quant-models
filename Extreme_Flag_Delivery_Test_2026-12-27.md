# ⚠ Extreme flag — did excluding it help? (paper test, 27 Dec 2026)

Follow-up to Stage 4 Experiment 2 (★ top-20) and the "⚠ Extreme prints 4" question.
Same lab code and cached panel as Stage 4: 19 sessions, 30 Nov–24 Dec 2026,
496 Nifty 500 symbols, signal day D → enter D+1, 5-session hold, India costs
(round-trip 0.323%). Benchmark window mean −2.73%. Paper/educational only, not advice.

## Variants (160 trades each unless noted)

| Variant | Mean/trade | Median | Win rate | Profit factor |
|---|---|---|---|---|
| ★ top-20, extreme prints **included** | −1.82% | −1.98% | 30.6% | 0.43 |
| ★ top-20, extreme prints **excluded** (Stage 4 baseline) | −2.02% | −1.98% | 31.2% | 0.37 |
| Excluded + **delivery % ≥ 30** | **−0.50%** | −1.12% | **38.1%** | **0.73** |
| Excluded + ★ persistence ≥ 3 of last 10 (99 trades) | −1.66% | −1.51% | 36.4% | 0.41 |
| Extreme prints only (10 trades) | +0.96% | −1.27% | 20.0% | 1.46 |

Extreme prints are rare among ★ names: 25 of 1,048 ★ instances in the window,
so excluding them barely moves the basket — in this tiny sample it slightly
hurt, because the replacements did worse. The flag stays useful as a caution
badge (one-day churn vs accumulation), but this sample gives no evidence that
excluding ⚠ names improves returns.

## Delivery-% threshold sensitivity (excl. extreme, ★ top-20)

| Delivery ≥ | 20% | 25% | 30% | 35% | 40% | 50% |
|---|---|---|---|---|---|---|
| Mean/trade | −1.65% | −1.41% | −0.50% | −0.95% | −1.21% | −1.08% |
| Win rate | 34.4% | 36.2% | 38.1% | 36.9% | 33.1% | 33.6% |

Delivery ≥30% was better than the baseline in both halves of the window
(first half −0.66% vs −2.05%; second half −0.22% vs −1.97%), and the curve
around 30% is smooth rather than a single spike — but every variant still
lost money, 19 sessions is far too short, and I tried several variants, so
this is a hypothesis to test properly (longer history, walk-forward, OOS in
Stage 5), **not** a reason to change the screener today.

## Recommendation

Keep ⚠ as caution-only. Carry "delivery % ≥ 30 quality gate" into Stage 5 as
a pre-registered hypothesis with longer history before any screener change.

Reproduction: `extreme_delivery_variants.py` beside this sheet, reusing
`~/workspace/stock-market-class/lab/` (data_contracts, screener, backtest).
