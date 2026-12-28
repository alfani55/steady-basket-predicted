import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import plan_orders, target_weights, BASKET

def hist(trend=1):
    return {s: [100 + trend * i for i in range(8)] for s in BASKET}

def test_weights_capped():
    w = target_weights(hist())
    assert w and sum(w.values()) <= 0.60 + 1e-9
    assert all(v <= 0.08 + 1e-9 for v in w.values())

def test_downtrend_holds_cash():
    assert target_weights(hist(-1)) == {}

def test_orders_tagged():
    orders = plan_orders(100_000, {s: 100.0 for s in BASKET}, hist(), "abcd1234")
    assert orders and all(o["client_order_id"].startswith("mf1.abcd1234.") for o in orders)

def test_day_stop():
    assert plan_orders(100_000, {s: 100.0 for s in BASKET}, hist(), "abcd1234", day_pnl=-0.03) == []
