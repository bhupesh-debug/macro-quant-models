import csv, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data_contracts import load_panel, sessions
from screener import screen, star_and_multiples
from backtest import run_basket, metrics, benchmark, trade_cost_pct
from validation import leakage_check, oos_split, walk_forward, shuffle_test
from fundamentals import load as load_fund, quality_score, coverage

panel, rep = load_panel()
uni = set()
with open(os.path.expanduser("~/workspace/indian-market-tracker/universe_nifty500.csv")) as fh:
    for r in csv.DictReader(fh): uni.add(r["googlefinance_symbol"].replace("NSE:",""))
panel = {s:v for s,v in panel.items() if s in uni}
dates = sessions(panel)
print("sessions", len(dates), dates[0], "->", dates[-1], "| symbols", len(panel),
      "| dup skipped", rep["duplicates_skipped"], "| bad", rep["bad_rows"])
print("round-trip cost %", round(100*(trade_cost_pct('buy')+trade_cost_pct('sell')),3))

def ema(vals, n):
    a=2/(n+1); e=vals[0]
    for v in vals[1:]: e=a*v+(1-a)*e
    return e

def sig_ema(panel, date):
    out=[]
    for s,rows in panel.items():
        hist=[r for r in rows if r["date"]<=date]
        if len(hist)<12: continue
        c=[r["close"] for r in hist]
        if ema(c[:-1],5)<=ema(c[:-1],10) and ema(c,5)>ema(c,10): out.append(s)
    return sorted(out)

def sig_star(panel, date):
    return [r["symbol"] for r in screen(panel,date) if r["star"] and not r["extreme"]][:20]

def sig_breakout(panel, date):
    out=[]
    for s,rows in panel.items():
        hist=[r for r in rows if r["date"]<=date]
        if len(hist)<11: continue
        prior=hist[-11:-1]; cur=hist[-1]
        if cur["close"]>max(r["close"] for r in prior) and \
           cur["volume"]>1.5*sum(r["volume"] for r in prior)/10: out.append(s)
    return sorted(out)

results={}
for name, fn in [("EXP1_EMA5_10_cross",sig_ema),("EXP2_star_top20",sig_star),
                 ("EXP3_10d_breakout_vol",sig_breakout)]:
    signals={d:fn(panel,d) for d in dates}
    signals={d:v for d,v in signals.items() if v}
    trades=run_basket(panel,signals,hold=5)
    train,test=oos_split(dates)
    tr=[t for t in trades if t["signal"]<=str(train[-1])]
    te=[t for t in trades if t["signal"]>str(train[-1])]
    results[name]={"signal_days":len(signals),"all":metrics(trades),
                   "train":metrics(tr),"test_oos":metrics(te),
                   "leakage":leakage_check(fn,panel,dates[len(dates)//2]),
                   "shuffle":shuffle_test(trades,None)}
    print(name, json.dumps(results[name]))

print("benchmark window", benchmark(panel,dates))
print("walk_forward folds", [(str(a[-1]),str(b[-1])) for a,b in walk_forward(dates)])
fetched,src,fdata=load_fund()
print("fundamentals",fetched,src,coverage(fdata))
top=sorted(((quality_score(v)[0],k) for k,v in fdata.items()),reverse=True)[:10]
print("quality top10",top)
dec24=[d for d in dates if str(d)=="2026-12-24"][0]
scr=screen(panel,dec24)
print("Dec24 screened",len(scr),"stars",sum(r['star'] for r in scr),
      "extreme",sum(r['extreme'] for r in scr),"top5",scr[:5])
json.dump(results,open(os.path.join(os.path.dirname(__file__),"results","experiments.json"),"w"),indent=1)
