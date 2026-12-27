"""Screener v2 logic reuse: star accumulation (CMP, volume, delivery qty
each above previous-5-session averages), multiples capped 3x for scoring,
extreme-print flag >5x volume + <10% delivery (-8). Definitions match
user's Top 1% Screener Dec 26 fix."""

def star_and_multiples(rows, i):
    """rows sorted by date; evaluate at index i using prior 5 sessions only."""
    if i < 5: return None
    prev, cur = rows[i-5:i], rows[i]
    avg = lambda k: sum(r[k] for r in prev)/5
    if avg("volume") == 0 or avg("deliv_qty") == 0: return None
    vm, dm = cur["volume"]/avg("volume"), cur["deliv_qty"]/avg("deliv_qty")
    star = cur["close"] > avg("close") and vm > 1 and dm > 1
    extreme = vm > 5 and cur["deliv_per"] < 10
    score = min(vm,3)*10 + min(dm,3)*10 + (20 if star else 0) - (8 if extreme else 0)
    return {"star": star, "vol_mult": round(vm,2), "deliv_mult": round(dm,2),
            "extreme": extreme, "score": round(score,1)}

def screen(panel, date):
    out = []
    for sym, rows in panel.items():
        idx = [j for j,r in enumerate(rows) if r["date"] == date]
        if not idx: continue
        r = star_and_multiples(rows, idx[0])
        if r: out.append({"symbol": sym, **r})
    return sorted(out, key=lambda x: -x["score"])
