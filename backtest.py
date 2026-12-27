"""Backtest engine v1: long-only equal-weight basket, signal at close D,
execution at close D+1 (no same-bar fill), India delivery costs.
Costs (Stage 1, Zerodha displayed): STT 0.1% buy+sell, exchange ~0.00345%,
SEBI 0.0001%, stamp 0.015% buy, GST 18% on (brokerage+exchange+SEBI),
brokerage delivery 0 (discount broker assumption, stated), DP Rs15.34/sell
per scrip approximated as % for basket. Slippage parameterised."""
import math, statistics

def trade_cost_pct(side, slippage_bps=5):
    stt = 0.001; exch = 0.0000345; sebi = 0.000001
    stamp = 0.00015 if side == "buy" else 0
    gst = 0.18*(exch+sebi)
    return stt+exch+sebi+stamp+gst+slippage_bps/10000

def run_basket(panel, signals, hold=5, slippage_bps=5):
    """signals: {date: [symbols]} decided at that date's close.
    Enter next session close, exit hold sessions after entry close."""
    dates = sorted({r["date"] for v in panel.values() for r in v})
    pos = {d:i for i,d in enumerate(dates)}
    by = {s:{r["date"]:r["close"] for r in rows} for s,rows in panel.items()}
    trades = []
    for d, syms in sorted(signals.items()):
        if d not in pos: continue
        ei, xi = pos[d]+1, pos[d]+1+hold
        if xi >= len(dates): continue
        ed, xd = dates[ei], dates[xi]
        for s in syms:
            if ed in by.get(s,{}) and xd in by[s]:
                gross = by[s][xd]/by[s][ed]-1
                net = gross - trade_cost_pct("buy",slippage_bps) - trade_cost_pct("sell",slippage_bps)
                trades.append({"symbol":s,"signal":str(d),"entry":str(ed),"exit":str(xd),
                               "gross":round(gross,4),"net":round(net,4)})
    return trades

def metrics(trades):
    if not trades: return {"trades":0}
    nets = [t["net"] for t in trades]
    wins = [n for n in nets if n>0]; losses=[n for n in nets if n<=0]
    eq, peak, mdd = 1.0, 1.0, 0.0
    for n in nets:  # sequential equal-weight approximation, stated as such
        eq *= (1+n/len(nets)*min(len(nets),20)/20) if False else (1+n*0.05)
        peak = max(peak,eq); mdd = min(mdd, eq/peak-1)
    return {"trades":len(nets),"win_rate":round(len(wins)/len(nets),3),
            "mean_net":round(statistics.mean(nets),4),
            "median_net":round(statistics.median(nets),4),
            "profit_factor":round(sum(wins)/abs(sum(losses)),2) if losses and sum(losses)!=0 else None,
            "approx_max_dd_5pct_pos":round(mdd,4)}

def benchmark(panel, dates):
    """Equal-weight all-symbol close-to-close over window (survivorship-biased
    universe = today's cache; labelled)."""
    rets=[]
    for rows in panel.values():
        m={r["date"]:r["close"] for r in rows}
        if dates[0] in m and dates[-1] in m: rets.append(m[dates[-1]]/m[dates[0]]-1)
    return {"symbols":len(rets),"mean_ret":round(statistics.mean(rets),4),
            "median_ret":round(statistics.median(rets),4)} if rets else {}
