#!/usr/bin/env python3
"""Live paper race runner: Yahoo quotes -> Steady Basket -> predicted.gg.
Uses the custom.predicted-gg connector helper (surrogate credential).
State (order counter, fills) in race-state.json beside this file."""
import json, os, sys, urllib.request
sys.path.insert(0, os.path.expanduser("~/workspace/custom-connectors/custom.predicted-gg/bin"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from predicted import call
from main import BASKET, plan_orders

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "race-state.json")

def yahoo(sym):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=1mo&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read())
    res = data["chart"]["result"][0]
    closes = [c for c in res["indicators"]["quote"][0]["close"] if c]
    return res["meta"]["regularMarketPrice"], closes

def main():
    commit8 = sys.argv[1]
    state = json.load(open(STATE)) if os.path.exists(STATE) else {"n": 0, "log": []}
    _, acct = call("GET", "/v1/account")
    equity = float(acct["equity"])
    _, pos = call("GET", "/v1/positions")
    held = {p["symbol"] for p in pos.get("positions", pos if isinstance(pos, list) else [])}
    prices, history = {}, {}
    for sym in BASKET:
        prices[sym], history[sym] = yahoo(sym)
    orders = [o for o in plan_orders(equity, prices, history, commit8)
              if o["symbol"] not in held]
    print(json.dumps({"equity": equity, "held": sorted(held),
                      "prices": prices, "planned": orders}, indent=2))
    for o in orders:
        state["n"] += 1
        o["client_order_id"] = f"mf1.{commit8}.{state['n']}"
        status, out = call("POST", "/v1/orders", o)
        rec = {"http": status, "order": out.get("order"), "error": out.get("code")}
        state["log"].append(rec)
        print(json.dumps(rec))
    json.dump(state, open(STATE, "w"), indent=2)

if __name__ == "__main__":
    main()
