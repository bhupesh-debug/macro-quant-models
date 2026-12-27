"""Validation harness: leakage, OOS split, walk-forward folds, shuffle test."""
import random, statistics

def leakage_check(signal_fn, panel, date):
    """Signal at date must be unchanged when future rows are deleted."""
    full = signal_fn(panel, date)
    cut = {s:[r for r in rows if r["date"]<=date] for s,rows in panel.items()}
    past = signal_fn(cut, date)
    return {"pass": full == past, "full_n": len(full), "past_n": len(past)}

def oos_split(dates, train_frac=0.6):
    k = int(len(dates)*train_frac); return dates[:k], dates[k:]

def walk_forward(dates, folds=3):
    n=len(dates); step=n//(folds+1)
    return [(dates[:step*(i+1)], dates[step*(i+1):step*(i+2)]) for i in range(folds)
            if step*(i+2) <= n]

def shuffle_test(trades, benchmark_mean, trials=500, seed=7):
    """Is mean net better than random sign flips? Crude, labelled."""
    if not trades: return {}
    nets=[t["net"] for t in trades]; obs=statistics.mean(nets); rng=random.Random(seed)
    better=sum(1 for _ in range(trials)
               if statistics.mean([n*rng.choice([1,-1]) for n in nets])>=obs)
    return {"obs_mean":round(obs,4),"p_signflip":round(better/trials,3),
            "benchmark_mean":benchmark_mean}
