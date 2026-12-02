#!/usr/bin/env python3
"""Generate the fictional "Acme Learning" datasets for the premise test.

Deterministic (seeded), standard library only:
    python3 evals/premise/generate.py          -> evals/premise/data/*.csv

All data is invented. Several quirks are planted on purpose (see TASKS.md).
"""
import csv
import math
import random
from datetime import date, datetime, timedelta
from pathlib import Path

import sys
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "data"
SEED = 20261201
R = random.Random(SEED)

PLANS = {"Starter": 29, "Pro": 79, "Team": 249}           # monthly list price
ANNUAL_MULT = 10                                           # annual price = 10 x monthly
ANNUAL_SHARE = {"Starter": 0.10, "Pro": 0.20, "Team": 0.35}
CHURN = {"Starter": 0.06, "Pro": 0.035, "Team": 0.02}      # monthly hazard, monthly billing
UPGRADE = {"Starter": ("Pro", 0.02), "Pro": ("Team", 0.01)}
DOWNGRADE = {"Pro": ("Starter", 0.01), "Team": ("Pro", 0.01)}
CHANNELS = [("paid_search", 0.35), ("paid_social", 0.20), ("content", 0.30), ("referral", 0.15)]


def months(start, end):
    y, m = start
    while (y, m) <= end:
        yield y, m
        m += 1
        if m == 13:
            y, m = y + 1, 1


def pick(weighted):
    x, acc = R.random(), 0.0
    for v, w in weighted:
        acc += w
        if x < acc:
            return v
    return weighted[-1][0]


def mkey(y, m):
    return f"{y:04d}-{m:02d}"


# ---------------------------------------------------------------- subscriptions
def gen_subscriptions():
    month_list = list(months((2025, 1), (2026, 11)))
    customers = {}       # id -> dict(state)
    snapshots, payments = [], []
    next_id = 1
    pay_id = 1
    for idx, (y, m) in enumerate(month_list):
        # new customers
        n_new = 40 + int(10 * math.sin(idx / 3)) + R.randint(0, 12)
        for _ in range(n_new):
            plan = pick([("Starter", 0.5), ("Pro", 0.35), ("Team", 0.15)])
            cid = f"C{next_id:05d}"
            next_id += 1
            customers[cid] = {
                "plan": plan,
                "interval": "year" if R.random() < ANNUAL_SHARE[plan] else "month",
                "channel": pick(CHANNELS),
                "active": True, "start_idx": idx, "renew_idx": idx,
                "day": R.randint(1, 28), "churned_idx": None,
            }
        for cid, c in customers.items():
            if c["start_idx"] == idx:
                pass
            elif c["active"]:
                # transitions at month boundary
                if c["interval"] == "month":
                    if R.random() < CHURN[c["plan"]]:
                        c["active"], c["churned_idx"] = False, idx
                        continue
                    if c["plan"] in UPGRADE and R.random() < UPGRADE[c["plan"]][1]:
                        c["plan"] = UPGRADE[c["plan"]][0]
                    elif c["plan"] in DOWNGRADE and R.random() < DOWNGRADE[c["plan"]][1]:
                        c["plan"] = DOWNGRADE[c["plan"]][0]
                else:
                    if (idx - c["renew_idx"]) % 12 == 0:
                        if R.random() < 0.20:
                            c["active"], c["churned_idx"] = False, idx
                            continue
            else:
                # reactivation within 6 months, always back on monthly billing
                if c["churned_idx"] is not None and idx - c["churned_idx"] <= 6 and R.random() < 0.03:
                    c["active"], c["interval"], c["renew_idx"] = True, "month", idx
                    c["churned_idx"] = None
                else:
                    continue
            if not c["active"]:
                continue
            price = PLANS[c["plan"]] * (ANNUAL_MULT if c["interval"] == "year" else 1)
            snapshots.append({"month": mkey(y, m), "customer_id": cid, "plan": c["plan"],
                              "billing_interval": c["interval"], "plan_price": price,
                              "status": "active", "acquisition_channel": c["channel"]})
            charge_due = c["interval"] == "month" or (idx - c["renew_idx"]) % 12 == 0
            if charge_due:
                d = date(y, m, c["day"]).isoformat()
                failed = c["interval"] == "month" and R.random() < 0.03
                charge_id = f"P{pay_id:06d}"
                payments.append({"payment_id": charge_id, "customer_id": cid, "date": d,
                                 "amount": price, "result": "failed" if failed else "paid", "refund_of": ""})
                pay_id += 1
                if failed:
                    # one retry 5 days later that succeeds half of the time
                    rd = (date(y, m, c["day"]) + timedelta(days=5)).isoformat()
                    ok = R.random() < 0.5
                    payments.append({"payment_id": f"P{pay_id:06d}", "customer_id": cid, "date": rd,
                                     "amount": price, "result": "paid" if ok else "failed", "refund_of": ""})
                    pay_id += 1
                elif c["interval"] == "month" and R.random() < 0.015:
                    rd = (date(y, m, c["day"]) + timedelta(days=R.randint(2, 10))).isoformat()
                    payments.append({"payment_id": f"P{pay_id:06d}", "customer_id": cid, "date": rd,
                                     "amount": -price, "result": "refunded", "refund_of": charge_id})
                    pay_id += 1
    return snapshots, payments, customers


def gen_spend():
    rows = []
    for y, m in months((2026, 7), (2026, 9)):
        rows += [
            {"month": mkey(y, m), "channel": "paid_search", "spend": 9000 + R.randint(-800, 800)},
            {"month": mkey(y, m), "channel": "paid_social", "spend": 6000 + R.randint(-600, 600)},
            {"month": mkey(y, m), "channel": "content", "spend": 4000},
            {"month": mkey(y, m), "channel": "brand_awareness", "spend": 3500},
        ]
    return rows


def gen_usage(snapshots):
    rows = []
    for s in snapshots:
        if s["month"] != "2026-11":
            continue
        scale = {"Starter": 0.6, "Pro": 1.5, "Team": 6.0}[s["plan"]]
        # heavy-tailed monthly usage (lognormal)
        inp = int(R.lognormvariate(math.log(1_500_000 * scale), 1.1))
        out = int(inp * R.uniform(0.15, 0.35))
        rows.append({"month": "2026-11", "customer_id": s["customer_id"], "plan": s["plan"],
                     "input_tokens": inp, "output_tokens": out})
    return rows


# ---------------------------------------------------------------- product events
LAST_TS = datetime(2026, 11, 30, 10, 0, 0)      # data export stopped mid-morning


def gen_events():
    users, events = [], []
    uid = 1
    day0 = date(2026, 6, 1)
    while day0 <= date(2026, 11, 16):
        n = 60 + R.randint(0, 30)
        for _ in range(n):
            u = f"U{uid:05d}"
            uid += 1
            ts0 = datetime.combine(day0 + timedelta(days=R.randint(0, 6)), datetime.min.time()) + timedelta(hours=R.randint(7, 22), minutes=R.randint(0, 59))
            if ts0 > LAST_TS:
                continue
            kind = pick([("power", 0.10), ("core", 0.30), ("casual", 0.30), ("lapsed", 0.30)])
            channel = pick(CHANNELS)
            users.append({"user_id": u, "signup_at": ts0.isoformat(sep=" "), "acquisition_channel": channel})
            events.append((u, ts0, "signup"))
            # setup
            if R.random() < {"power": 0.95, "core": 0.85, "casual": 0.65, "lapsed": 0.4}[kind]:
                st = ts0 + timedelta(hours=R.uniform(0.1, 60))
                events.append((u, st, "profile_completed"))
            base = {"power": 0.75, "core": 0.40, "casual": 0.15, "lapsed": 0.35}[kind]
            floor = {"power": 0.60, "core": 0.30, "casual": 0.08, "lapsed": 0.0}[kind]
            decay = {"power": 30, "core": 25, "casual": 20, "lapsed": 6}[kind]
            d = 0
            while True:
                day_ts = datetime.combine(ts0.date() + timedelta(days=d), datetime.min.time())
                if day_ts > LAST_TS:
                    break
                p = floor + (base - floor) * math.exp(-d / decay)
                if d == 0:
                    p = max(p, 0.6)
                if R.random() < p:
                    t = day_ts + timedelta(hours=R.randint(6, 23), minutes=R.randint(0, 59))
                    if d == 0:
                        t = max(t, ts0 + timedelta(minutes=5))
                    if t > LAST_TS:
                        break
                    events.append((u, t, "session_start"))
                    k = {"power": 3, "core": 2, "casual": 1, "lapsed": 1}[kind]
                    for j in range(R.randint(1, k)):
                        events.append((u, t + timedelta(minutes=5 + 12 * j), "lesson_completed"))
                d += 1
        day0 += timedelta(days=7)
    # some users complete a lesson before finishing their profile (out-of-order)
    rows = []
    for u, t, e in sorted(events, key=lambda x: (x[0], x[1])):
        rows.append({"user_id": u, "event_time": t.isoformat(sep=" "), "event": e, "source": "app"})
        # mirrored duplicates from a second tracking source during Aug-Sep 2026
        if e == "lesson_completed" and date(2026, 8, 1) <= t.date() <= date(2026, 9, 30) and R.random() < 0.15:
            rows.append({"user_id": u, "event_time": t.isoformat(sep=" "), "event": e, "source": "web_v2_mirror"})
    rows = [r for r in rows if datetime.fromisoformat(r["event_time"]) <= LAST_TS]
    return users, rows


def write(name, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def main():
    snaps, pays, _ = gen_subscriptions()
    write("mrr_snapshots.csv", snaps)
    write("payments.csv", pays)
    write("marketing_spend.csv", gen_spend())
    write("ai_usage.csv", gen_usage(snaps))
    users, events = gen_events()
    write("users.csv", users)
    write("events.csv", events)


if __name__ == "__main__":
    main()
