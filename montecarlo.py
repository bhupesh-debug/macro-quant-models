"""Monte Carlo Exp 8/9 (Stage 5): trade-sequence bootstrap + sizing.
Input: list of net trade returns (fractions). Paper/educational only."""
import random, statistics

def _pct(sorted_vals, q):
    if not sorted_vals: return None
    i = min(len(sorted_vals)-1, max(0,int(q*len(sorted_vals))))
    return round(sorted_vals[i],4)

def sequence_mc(nets, risk_frac=0.05, trials=2000, seed=7):
    """Bootstrap resample trades with replacement, compound at risk_frac
    of equity per trade (sequential approximation, stated)."""
    if not nets: return {}
    rng = random.Random(seed); finals=[]; dds=[]; ruin=0
    for _ in range(trials):
        eq=peak=1.0; mdd=0.0
        for _ in range(len(nets)):
            eq *= (1+risk_frac*rng.choice(nets)); peak=max(peak,eq)
            mdd=min(mdd,eq/peak-1)
            if eq<=0.5: ruin+=1; break
        finals.append(eq-1); dds.append(mdd)
    finals.sort(); dds.sort()
    return {"trades":len(nets),"risk_frac":risk_frac,"trials":trials,
            "final_p5":_pct(finals,.05),"final_median":_pct(finals,.5),
            "final_p95":_pct(finals,.95),"prob_final_negative":round(
                sum(1 for f in finals if f<0)/trials,3),
            "dd_median":_pct(dds,.5),"dd_p5_worst":_pct(dds,.05),
            "prob_halved":round(ruin/trials,4)}

def sizing_table(nets, risks=(0.01,0.02,0.05,0.10)):
    return {f"risk_{int(r*100)}pct": sequence_mc(nets,r) for r in risks}
