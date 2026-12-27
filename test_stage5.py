import os, sys, unittest, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__),".."))
from paper import PaperAccount, RiskReject
from montecarlo import sequence_mc

class T(unittest.TestCase):
    def test_buy_sell_pnl_and_audit(self):
        with tempfile.TemporaryDirectory() as td:
            ap=os.path.join(td,"audit.jsonl")
            a=PaperAccount(100000,max_pos_pct=0.5,audit_path=ap)
            a.buy("AAA",100,100,"2026-12-24")
            r=a.sell("AAA",100,110,"2026-12-29")
            self.assertGreater(r["pnl"],800)  # ~1000 gross minus costs/slippage
            self.assertEqual(a.positions,{})
            self.assertGreaterEqual(len(open(ap).readlines()),3)
    def test_risk_limits(self):
        a=PaperAccount(100000,max_positions=1,max_pos_pct=0.5)
        a.buy("AAA",100,100,"d")
        with self.assertRaises(RiskReject): a.buy("BBB",10,100,"d")
        b=PaperAccount(100000,max_pos_pct=0.05)
        with self.assertRaises(RiskReject): b.buy("AAA",100,100,"d")
    def test_kill_switch(self):
        a=PaperAccount(100000,daily_loss_limit_pct=0.02,max_pos_pct=1.0)
        a.buy("AAA",900,100,"d")
        with self.assertRaises(RiskReject):
            a.buy("BBB",1,100,"d",prices={"AAA":90,"BBB":100})
    def test_mc_negative_edge(self):
        r=sequence_mc([-0.02]*50+[0.01]*50,risk_frac=0.05,trials=500)
        self.assertGreater(r["prob_final_negative"],0.8)
        self.assertLess(r["dd_median"],0)
if __name__=="__main__": unittest.main()
