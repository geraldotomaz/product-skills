#!/usr/bin/env python3
"""Retention recipes from an event export. Standard library only; prints a short summary.

    python3 retention_metrics.py tiers      --events events.csv --signups users.csv [options]
    python3 retention_metrics.py activation --events events.csv --signups users.csv [options]
    python3 retention_metrics.py dormancy   --events events.csv --signups users.csv [options]

Column names and the core action are parameters, so any export works:
  --user-col user_id --time-col event_time --event-col event --action lesson_completed
  --signup-user-col user_id --signup-col signup_at --filter source=app (repeatable)
  --end YYYY-MM-DD   last complete day (default: the day before the last event)

Rules follow SKILL.md: distinct active days (duplicates cannot inflate them), tier shares over users
active in the window, eligibility by signup date, activation chosen by highest phi with >= 30 users
in each group, natural return measured by time dormant.
"""
import argparse
import csv
import math
from collections import defaultdict
from datetime import date, datetime, timedelta


def parse_day(text):
    return datetime.fromisoformat(text.strip().replace("Z", "+00:00")).date()


def load(args):
    filters = [f.split("=", 1) for f in args.filter]
    days = defaultdict(set)
    last = date.min
    with open(args.events, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            d = parse_day(row[args.time_col])
            last = max(last, d)
            if row[args.event_col] != args.action or any(row.get(k) != v for k, v in filters):
                continue
            days[row[args.user_col]].add(d)
    signups = {}
    with open(args.signups, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            signups[row[args.signup_user_col]] = parse_day(row[args.signup_col])
    end = date.fromisoformat(args.end) if args.end else last - timedelta(days=1)
    return days, signups, end


def pct(a, b):
    return f"{100 * a / b:.1f}%" if b else "n/a"


def tiers(args):
    days, signups, end = load(args)
    start = end - timedelta(days=args.window - 1)
    eligible = [u for u, s in signups.items() if s < start]
    counts = {u: sum(1 for d in days.get(u, ()) if start <= d <= end) for u in eligible}
    active = {u: c for u, c in counts.items() if c > 0}
    cuts = [int(x) for x in args.cuts.split(",")]  # upper bounds of casual and core
    names = [("casual", 1, cuts[0]), ("core", cuts[0] + 1, cuts[1]), ("power", cuts[1] + 1, args.window)]
    print(f"window {start}..{end} ({args.window} complete days); eligible = signed up before {start}: {len(eligible)}")
    print(f"active in window: {len(active)} ({pct(len(active), len(eligible))} of eligible); inactive: {len(eligible) - len(active)}")
    print("tier | active days | users | share of active")
    for name, lo, hi in names:
        n = sum(1 for c in active.values() if lo <= c <= hi)
        print(f"{name} | {lo}-{hi} | {n} | {pct(n, len(active))}")
    if active:
        vals = sorted(active.values())
        print(f"median active days among active: {vals[len(vals) // 2]}")


def two_by_two(rows, cand):
    a = b = c = d = 0  # a: hit & retained, b: hit & not, c: miss & retained, d: miss & not
    for hit_count, retained in rows:
        hit = hit_count >= cand
        if hit and retained: a += 1
        elif hit: b += 1
        elif retained: c += 1
        else: d += 1
    return a, b, c, d


def log_ci(est, se):
    return (math.exp(math.log(est) - 1.96 * se), math.exp(math.log(est) + 1.96 * se)) if est > 0 and se else (float("nan"),) * 2


def activation(args):
    days, signups, end = load(args)
    lo, hi = [int(x) for x in args.retained.split("-")]
    eligible = [u for u, s in signups.items() if s + timedelta(days=hi) <= end]
    print(f"retained = core action on any day {lo}-{hi} after signup; eligible (signed up >= {hi} days before {end}): {len(eligible)}")
    print("window | threshold | reach | PPV | NPV | risk ratio (95% CI) | phi | groups")
    best = None
    for window in [int(x) for x in args.windows.split(",")]:
        rows = []
        for u in eligible:
            s = signups[u]
            ds = days.get(u, set())
            first = sum(1 for d in ds if 0 <= (d - s).days < window)
            retained = any(lo <= (d - s).days <= hi for d in ds)
            rows.append((first, retained))
        for cand in range(1, args.max_threshold + 1):
            a, b, c, d = two_by_two(rows, cand)
            n1, n0 = a + b, c + d
            if not n1 or not n0:
                continue
            ppv, npv = a / n1, d / n0
            rr = ppv / (c / n0) if c else float("inf")
            se = math.sqrt(max(1 / a - 1 / n1 + 1 / c - 1 / n0, 0)) if a and c else 0
            lo_ci, hi_ci = log_ci(rr, se) if rr != float("inf") else (float("nan"),) * 2
            den = math.sqrt(n1 * n0 * (a + c) * (b + d))
            phi = (a * d - b * c) / den if den else 0
            ok = n1 >= 30 and n0 >= 30
            print(f"{window}d | >= {cand} days | {pct(n1, len(rows))} | {ppv:.2f} | {npv:.2f} | {rr:.2f} ({lo_ci:.2f}-{hi_ci:.2f}) | {phi:.3f} | {n1}/{n0}{'' if ok else ' (<30)'}")
            if ok and (best is None or phi > best[0]):
                best = (phi, window, cand, n1, n0)
    if best:
        print(f"rule: highest phi with >= 30 users per group -> core action on >= {best[2]} distinct days within {best[1]} days of signup (phi {best[0]:.3f}, {best[3]}/{best[4]})")


def dormancy(args):
    days, signups, end = load(args)
    edges = [int(x) for x in args.buckets.split(",")]
    labels = [f"{a}-{b - 1}" for a, b in zip(edges, edges[1:])] + [f"{edges[-1]}+"]

    def bucket(gap):
        for i in range(len(edges) - 1, -1, -1):
            if gap >= edges[i]:
                return i
        return None

    never = [u for u in signups if not days.get(u)]
    current = defaultdict(int)
    for u, ds in days.items():
        b = bucket((end - max(ds)).days)
        if b is not None:
            current[b] += 1
    # natural return: at weekly snapshots, users dormant for g days; share active again within the next `horizon` days
    seen, back = defaultdict(int), defaultdict(int)
    first_day = min(signups.values())
    snap = first_day + timedelta(days=edges[-1])
    while snap + timedelta(days=args.horizon) <= end:
        for u, ds in days.items():
            past = [d for d in ds if d <= snap]
            if not past:
                continue
            b = bucket((snap - max(past)).days)
            if b is None or b == 0:
                continue
            seen[b] += 1
            if any(snap < d <= snap + timedelta(days=args.horizon) for d in ds):
                back[b] += 1
        snap += timedelta(days=7)
    print(f"as of {end}: never did the core action: {len(never)} of {len(signups)} signups")
    print(f"days since last core action | users now | natural return within {args.horizon} days (pooled weekly snapshots)")
    for i, lab in enumerate(labels):
        rate = pct(back[i], seen[i]) if i else "(active)"
        print(f"{lab} | {current[i]} | {rate} (n={seen[i]})" if i else f"{lab} | {current[i]} | {rate}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("recipe", choices=["tiers", "activation", "dormancy"])
    p.add_argument("--events", required=True)
    p.add_argument("--signups", required=True)
    p.add_argument("--user-col", default="user_id")
    p.add_argument("--time-col", default="event_time")
    p.add_argument("--event-col", default="event")
    p.add_argument("--action", default="lesson_completed", help="value of --event-col that counts as the core action")
    p.add_argument("--signup-user-col", default="user_id")
    p.add_argument("--signup-col", default="signup_at")
    p.add_argument("--filter", action="append", default=[], help="col=value, keep only matching events")
    p.add_argument("--end", help="last complete day, YYYY-MM-DD")
    p.add_argument("--window", type=int, default=28, help="tiers: window in complete days")
    p.add_argument("--cuts", default="3,11", help="tiers: upper bounds of casual and core")
    p.add_argument("--windows", default="7,14", help="activation: days after signup to count")
    p.add_argument("--max-threshold", type=int, default=7)
    p.add_argument("--retained", default="29-56", help="activation: days after signup that define retained")
    p.add_argument("--buckets", default="0,7,14,30,60,90", help="dormancy: lower edges in days")
    p.add_argument("--horizon", type=int, default=30, help="dormancy: days to count a return")
    args = p.parse_args()
    {"tiers": tiers, "activation": activation, "dormancy": dormancy}[args.recipe](args)


if __name__ == "__main__":
    main()
