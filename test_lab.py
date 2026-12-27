import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__),".."))
from data_contracts import load_panel
from screener import star_and_multiples
from backtest import trade_cost_pct, run_basket
from fundamentals import quality_score
from validation import leakage_check
from datetime import date, timedelta

def rows(closes, vols=None, delivs=None):
    vols=vols or [100]*len(closes); delivs=delivs or [50]*len(closes)
    return [{"date":date(2026,12,1)+timedelta(days=i),"close":c,"volume":v,
             "deliv_qty":d,"deliv_per":50} for i,(c,v,d) in enumerate(zip(closes,vols,delivs))]

class T(unittest.TestCase):
    def test_star(self):
        r=rows([10,10,10,10,10,11],[100]*5+[200],[50]*5+[100])
        self.assertTrue(star_and_multiples(r,5)["star"])
    def test_no_star_price_down(self):
        r=rows([10,10,10,10,10,9],[100]*5+[200],[50]*5+[100])
        self.assertFalse(star_and_multiples(r,5)["star"])
    def test_extreme(self):
        r=rows([10]*5+[11],[100]*5+[600],[50]*6)
        r[5]["deliv_per"]=5
        self.assertTrue(star_and_multiples(r,5)["extreme"])
    def test_costs_positive(self):
        self.assertGreater(trade_cost_pct("buy")+trade_cost_pct("sell"),0.002)
    def test_missing_neutral(self):
        s,why=quality_score({})
        self.assertEqual(s,0.0)
    def test_panel_loads_and_dedupes(self):
        panel,rep=load_panel()
        self.assertGreater(len(panel),1000)
        self.assertTrue(rep["duplicates_skipped"])  # Dec25 holiday duplicate
    def test_leakage(self):
        panel,_=load_panel()
        from screener import screen
        d=sorted({r["date"] for v in panel.values() for r in v})[10]
        self.assertTrue(leakage_check(lambda p,dt:[r["symbol"] for r in screen(p,dt)],panel,d)["pass"])
    def test_no_same_bar_fill(self):
        panel={"AAA":rows([10,10,20,20,20,20,20,20])}
        d=panel["AAA"][0]["date"]
        tr=run_basket(panel,{d:["AAA"]},hold=2)
        self.assertEqual(tr[0]["entry"],str(panel["AAA"][1]["date"]))
if __name__=="__main__": unittest.main()
