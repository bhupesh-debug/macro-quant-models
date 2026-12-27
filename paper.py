"""Paper-trading prototype (Stage 5). Virtual capital only — no broker,
no live orders, ever, from this module. Simulated fills at supplied price
+ slippage; India delivery costs reused from backtest.trade_cost_pct.
Risk limits enforced in code; every event appended to audit log."""
import json, os
from backtest import trade_cost_pct

class RiskReject(Exception): pass

class PaperAccount:
    def __init__(self, capital=1_000_000, max_positions=20, max_pos_pct=0.10,
                 daily_loss_limit_pct=0.02, slippage_bps=5, audit_path=None):
        self.cash = float(capital); self.start = float(capital)
        self.positions = {}          # symbol -> {qty, avg_price, entry_date}
        self.orders = []; self.realised = 0.0
        self.max_positions = max_positions; self.max_pos_pct = max_pos_pct
        self.daily_loss_limit_pct = daily_loss_limit_pct
        self.slippage_bps = slippage_bps; self.audit_path = audit_path
        self.day_start_equity = float(capital); self.halted = False
        self._audit({"event":"init","capital":capital})

    def _audit(self, rec):
        if self.audit_path:
            with open(self.audit_path,"a") as fh: fh.write(json.dumps(rec)+"\n")

    def equity(self, prices):
        return self.cash + sum(p["qty"]*prices.get(s,p["avg_price"])
                               for s,p in self.positions.items())

    def new_day(self, prices):
        self.day_start_equity = self.equity(prices); self.halted = False
        self._audit({"event":"new_day","equity":round(self.day_start_equity,2)})

    def _check_halt(self, prices):
        eq = self.equity(prices)
        if eq < self.day_start_equity*(1-self.daily_loss_limit_pct):
            self.halted = True
            self._audit({"event":"kill_switch","equity":round(eq,2)})
        return self.halted

    def buy(self, symbol, qty, price, date, prices=None):
        prices = prices or {symbol: price}
        if self._check_halt(prices): raise RiskReject("daily loss kill-switch active")
        if symbol not in self.positions and len(self.positions) >= self.max_positions:
            raise RiskReject("max positions")
        fill = price*(1+self.slippage_bps/10000)
        cost = qty*fill; fees = cost*trade_cost_pct("buy",0)
        if cost+fees > self.cash: raise RiskReject("insufficient cash")
        if cost > self.max_pos_pct*self.equity(prices) and symbol not in self.positions:
            raise RiskReject("position size limit")
        self.cash -= cost+fees
        p = self.positions.setdefault(symbol,{"qty":0,"avg_price":0.0,"entry_date":str(date)})
        p["avg_price"] = (p["avg_price"]*p["qty"]+cost)/(p["qty"]+qty); p["qty"] += qty
        rec = {"event":"buy","symbol":symbol,"qty":qty,"fill":round(fill,4),
               "fees":round(fees,2),"date":str(date),"cash":round(self.cash,2)}
        self.orders.append(rec); self._audit(rec); return rec

    def sell(self, symbol, qty, price, date):
        p = self.positions.get(symbol)
        if not p or qty > p["qty"]: raise RiskReject("no/insufficient position")
        fill = price*(1-self.slippage_bps/10000)
        proceeds = qty*fill; fees = proceeds*trade_cost_pct("sell",0)
        pnl = proceeds-fees-qty*p["avg_price"]
        self.cash += proceeds-fees; self.realised += pnl; p["qty"] -= qty
        if p["qty"] == 0: del self.positions[symbol]
        rec = {"event":"sell","symbol":symbol,"qty":qty,"fill":round(fill,4),
               "fees":round(fees,2),"pnl":round(pnl,2),"date":str(date),
               "cash":round(self.cash,2)}
        self.orders.append(rec); self._audit(rec); return rec

    def report(self, prices):
        eq = self.equity(prices)
        return {"equity":round(eq,2),"cash":round(self.cash,2),
                "return_pct":round(100*(eq/self.start-1),3),
                "realised_pnl":round(self.realised,2),
                "open_positions":len(self.positions),"orders":len(self.orders),
                "halted":self.halted}
