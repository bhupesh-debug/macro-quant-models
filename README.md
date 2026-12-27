# AI Quant Research Academy + Lab

Paper/educational only — **not investment advice, no live orders, ever.**
Live-order code is absent by design; `scripts/check_boundary.py` gates CI.

Build your own AI stock-market masterclass: reverse-engineered curriculum
(`docs/STAGE1..6`), ELI5-to-production course (`academy/`), and a quant
research lab (`lab/`) on NSE bhavcopy + hybrid India/USA data, free-first.
Success metrics are reproducibility and coverage — never returns.

## Reproduce
```
make test        # unit tests + boundary gate
make reproduce   # Dec-24 fixture: star 28, extreme 4 (Stage 4 baseline)
```
Data: raw exchange files are gitignored (licence); `data/manifest.json`
carries sha256 hashes so inputs can be verified or refetched.
See `DATA_LICENCE.md`. Direction confirmed 27 Dec 2026: both products,
India+USA, hybrid data, free-first.
