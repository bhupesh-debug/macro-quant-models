"""Stage 5 runner: pre-registered delivery>=30 test on untouched Oct-Nov
2026 data (PREREG_delivery30_2026-12-27.md, sha256 d8382484...), Monte
Carlo Exp8/9, paper prototype demo. Screener unchanged. Paper only."""
import csv, json, os, random, statistics, sys
sys.path.insert(0, os.path.dirname(__file__))
from data_contracts import load_panel, sessions
from screener import screen
from backtest import run_basket, metrics, benchmark
from montecarlo import sequence_mc, sizing_table
from paper import PaperAccount

HERE=os.path.dirname(__file__)
hist,rep_h=load_panel(os.path.join(HERE,"data_history"))
disc,rep_d=load_panel()  # tracker cache 30Nov-24Dec (+25 dup skipped)
panel={}
for src in (hist,disc):
    for s,rows in src.items(): panel.setdefault(s,[]).extend(rows)
for s in panel:
    seen={}; 
    for r in panel[s]: seen[r["date"]]=r
    panel[s]=[seen[d] for d in sorted(seen)]
uni=set()
with open(os.path.expanduser("~/workspace/indian-market-tracker/universe_nifty500.csv")) as fh:
    for r in csv.DictReader(fh): uni.add(r["googlefinance_symbol"].replace("NSE:",""))
panel={s:v for s,v in panel.items() if s in uni}
dates=sessions(panel)
from datetime import date
test_dates=[d for d in dates if date(2026,10,1)<=d<=date(2026,11,27)]
deliv={(s,r["date"]):r["deliv_per"] for s,rows in panel.items() for r in rows}
close={(s,r["date"]):r["close"] for s,rows in panel.items() for r in rows}
print("sessions total",len(dates),dates[0],dates[-1],"test",len(test_dates),
      test_dates[0],test_dates[-1],"symbols",len(panel),
      "hist dup",rep_h["duplicates_skipped"],"bad",rep_h["bad_rows"])
print("benchmark test window",benchmark(panel,test_dates))

def candidates(d):
    return [r for r in screen(panel,d) if r["star"] and not r["extreme"]]
def baskets(d, deliv_override=None):
    cand=candidates(d)
    base=[r["symbol"] for r in cand[:20]]
    gated=[r["symbol"] for r in cand
           if (deliv_override or deliv).get((r["symbol"],d),0)>=30][:20]
    return base,gated

sig_base={}; sig_gate={}
for d in test_dates:
    b,g=baskets(d)
    if b: sig_base[d]=b
    if g: sig_gate[d]=g
tr_base=run_basket(panel,sig_base,hold=5); tr_gate=run_basket(panel,sig_gate,hold=5)
def mean(tr): return statistics.mean([t["net"] for t in tr]) if tr else None
diff=mean(tr_gate)-mean(tr_base)
print("BASE",json.dumps(metrics(tr_base))); print("GATE",json.dumps(metrics(tr_gate)))
print("diff mean",round(diff,4),"signal days",len(sig_base),len(sig_gate))

# folds: chronological thirds of signal dates; halves
sd=sorted(sig_base); n=len(sd)
folds=[sd[:n//3],sd[n//3:2*n//3],sd[2*n//3:]]
fold_out=[]
for f in folds:
    fb=[t for t in tr_base if t["signal"] in {str(x) for x in f}]
    fg=[t for t in tr_gate if t["signal"] in {str(x) for x in f}]
    fold_out.append({"from":str(f[0]),"to":str(f[-1]),"base":metrics(fb),
                     "gate":metrics(fg),
                     "diff":round(mean(fg)-mean(fb),4) if fb and fg else None})
    print("FOLD",json.dumps(fold_out[-1]))
mid=sd[n//2]
halves={}
for name,cond in [("h1",lambda t:t["signal"]<str(mid)),("h2",lambda t:t["signal"]>=str(mid))]:
    hb=[t for t in tr_base if cond(t)]; hg=[t for t in tr_gate if cond(t)]
    halves[name]={"base":metrics(hb),"gate":metrics(hg),
                  "diff":round(mean(hg)-mean(hb),4)}
    print(name,json.dumps(halves[name]))

# date-block bootstrap of diff
rng=random.Random(7)
by_date_b={}; by_date_g={}
for t in tr_base: by_date_b.setdefault(t["signal"],[]).append(t["net"])
for t in tr_gate: by_date_g.setdefault(t["signal"],[]).append(t["net"])
alld=sorted(set(by_date_b)|set(by_date_g)); diffs=[]
for _ in range(2000):
    samp=[rng.choice(alld) for _ in alld]
    b=[x for d in samp for x in by_date_b.get(d,[])]
    g=[x for d in samp for x in by_date_g.get(d,[])]
    if b and g: diffs.append(statistics.mean(g)-statistics.mean(b))
diffs.sort()
boot={"ci95":[round(diffs[int(.025*len(diffs))],4),round(diffs[int(.975*len(diffs))],4)],
      "prob_diff_positive":round(sum(1 for x in diffs if x>0)/len(diffs),3)}
print("BOOT",boot)

# within-date label permutation
perm_better=0; TRIALS=500
cand_by_date={d:candidates(d) for d in test_dates}
for _ in range(TRIALS):
    over=dict(deliv)
    for d,cand in cand_by_date.items():
        vals=[deliv.get((r["symbol"],d),0) for r in cand]; rng.shuffle(vals)
        for r,v in zip(cand,vals): over[(r["symbol"],d)]=v
    sg={}
    for d in test_dates:
        cand=cand_by_date[d]
        g=[r["symbol"] for r in cand if over.get((r["symbol"],d),0)>=30][:20]
        if g: sg[d]=g
    tg=run_basket(panel,sg,hold=5)
    if tg and mean(tg)-mean(tr_base)>=diff: perm_better+=1
perm={"p":round(perm_better/TRIALS,3),"trials":TRIALS}
print("PERM",perm)

# Monte Carlo Exp8/9 on Exp2-style trades: discovery+test gated & baseline
disc_dates=[d for d in dates if d>=date(2026,11,30)]
def trades_for(dlist,gated):
    sig={}
    for d in dlist:
        b,g=baskets(d); sel=g if gated else b
        if sel: sig[d]=sel
    return run_basket(panel,sig,hold=5)
mc={}
for name,tr in [("test_base",tr_base),("test_gate",tr_gate),
                ("disc_base",trades_for(disc_dates,False)),
                ("disc_gate",trades_for(disc_dates,True))]:
    nets=[t["net"] for t in tr]
    mc[name]={"metrics":metrics(tr),"sizing":sizing_table(nets)}
    print("MC",name,json.dumps(mc[name]["sizing"]))

# Paper prototype demo: gated basket signal 2026-11-20, enter next session, exit +5
demo_date=[d for d in test_dates if str(d)=="2026-11-20"][0]
_,g=baskets(demo_date)
pos={d:i for i,d in enumerate(dates)}
ed,xd=dates[pos[demo_date]+1],dates[pos[demo_date]+6]
acct=PaperAccount(1_000_000,max_positions=20,max_pos_pct=0.10,
                  audit_path=os.path.join(HERE,"results","paper_audit.jsonl"))
if os.path.exists(acct.audit_path): os.remove(acct.audit_path)
acct=PaperAccount(1_000_000,max_positions=20,max_pos_pct=0.10,
                  audit_path=os.path.join(HERE,"results","paper_audit.jsonl"))
per=1_000_000*0.05
bought=[]
for s in g:
    px=close.get((s,ed))
    if px: acct.buy(s,int(per//px),px,ed); bought.append(s)
for s in list(acct.positions):
    acct.sell(s,acct.positions[s]["qty"],close[(s,xd)],xd)
paper_demo={"signal":str(demo_date),"entry":str(ed),"exit":str(xd),
            "symbols":bought,"report":acct.report({})}
print("PAPER",json.dumps(paper_demo))

out={"test_sessions":len(test_dates),"test_from":str(test_dates[0]),
     "test_to":str(test_dates[-1]),"symbols":len(panel),
     "benchmark":benchmark(panel,test_dates),
     "base":metrics(tr_base),"gate":metrics(tr_gate),"diff":round(diff,4),
     "folds":fold_out,"halves":halves,"bootstrap":boot,"permutation":perm,
     "montecarlo":mc,"paper_demo":paper_demo}
json.dump(out,open(os.path.join(HERE,"results","stage5.json"),"w"),indent=1)
print("saved results/stage5.json")
