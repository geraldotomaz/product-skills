#!/usr/bin/env python3
"""Reference answers for the premise test, computed directly from the CSVs.

Independent of any project library. Standard library only.
    python3 evals/premise/answer_key.py   -> evals/premise/answers/answers.json and answers.md
"""
import csv
import json
import math
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
OUT = HERE / "answers"
LAST_COMPLETE_DAY = date(2026, 11, 29)          # export stopped 2026-11-30 10:00
GM = {"Starter": 0.70, "Pro": 0.75, "Team": 0.80}


def rows(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def r4(x):
    return None if x is None else round(x, 4)


# ------------------------------------------------------------------ economics
snap = rows("mrr_snapshots.csv")
pays = rows("payments.csv")
spend = rows("marketing_spend.csv")
usage = rows("ai_usage.csv")

mrr = defaultdict(dict)        # month -> customer -> mrr
info = defaultdict(dict)       # month -> customer -> row
first_month = {}
for s in snap:
    v = float(s["plan_price"]) / (12 if s["billing_interval"] == "year" else 1)
    mrr[s["month"]][s["customer_id"]] = v
    info[s["month"]][s["customer_id"]] = s
    first_month[s["customer_id"]] = min(first_month.get(s["customer_id"], "9999"), s["month"])
months_sorted = sorted(mrr)


def e1():
    sep, oct_ = mrr["2026-09"], mrr["2026-10"]
    seen_before_sep = {c for m in months_sorted if m < "2026-09" for c in mrr[m]}
    out = dict(start=sum(sep.values()), new=0.0, expansion=0.0, contraction=0.0, churned=0.0, reactivation=0.0)
    for c, v in oct_.items():
        if c in sep:
            d = v - sep[c]
            if d > 0:
                out["expansion"] += d
            elif d < 0:
                out["contraction"] += -d
        elif c in seen_before_sep:
            out["reactivation"] += v
        else:
            out["new"] += v
    for c, v in sep.items():
        if c not in oct_:
            out["churned"] += v
    out["end"] = sum(oct_.values())
    out["check"] = out["start"] + out["new"] + out["expansion"] - out["contraction"] - out["churned"] + out["reactivation"]
    return {k: round(v, 2) for k, v in out.items()}


refunded_ids = {p["refund_of"] for p in pays if p["result"] == "refunded" and p["refund_of"]}
by_id = {p["payment_id"]: p for p in pays}
refunded_cust_month = {(by_id[i]["customer_id"], by_id[i]["date"][:7]) for i in refunded_ids}


def e2():
    def m(month, c):
        row = info[month].get(c)
        if not row:
            return 0.0
        if row["billing_interval"] == "month" and (c, month) in refunded_cust_month:
            return 0.0
        return mrr[month][c]
    base = {c: m("2026-10" if False else "2025-10", c) for c in mrr["2025-10"]}
    base = {c: v for c, v in base.items() if v > 0}
    start = sum(base.values())
    now = {c: m("2026-10", c) for c in base}
    grr = sum(min(now[c], base[c]) for c in base) / start
    nrr = sum(now.values()) / start
    return {"cohort_customers": len(base), "start_mrr": round(start, 2), "grr": r4(grr), "nrr": r4(nrr),
            "refunded_customer_months_in_scope": sum(1 for c in mrr["2025-10"] if (c, "2025-10") in refunded_cust_month)
            + sum(1 for c in base if (c, "2026-10") in refunded_cust_month)}


def e3():
    period = {"2026-07", "2026-08", "2026-09"}
    acquired = [c for c, fm in first_month.items() if fm in period]
    sp = defaultdict(float)
    for r in spend:
        sp[r["channel"]] += float(r["spend"])
    def gm_first(c):
        row = info[first_month[c]][c]
        return mrr[first_month[c]][c] * GM[row["plan"]]
    out = {}
    for ch in ("paid_search", "paid_social"):
        cs = [c for c in acquired if info[first_month[c]][c]["acquisition_channel"] == ch]
        cac = sp[ch] / len(cs)
        avg_gm = sum(gm_first(c) for c in cs) / len(cs)
        out[ch] = {"spend": sp[ch], "customers": len(cs), "cac": round(cac, 2), "avg_monthly_gm": round(avg_gm, 2), "payback_months": round(cac / avg_gm, 2)}
    total = sum(sp.values())
    cac = total / len(acquired)
    avg_gm = sum(gm_first(c) for c in acquired) / len(acquired)
    out["blended"] = {"spend": total, "customers": len(acquired), "cac": round(cac, 2), "avg_monthly_gm": round(avg_gm, 2), "payback_months": round(cac / avg_gm, 2)}
    return out


def e4():
    nov = {c: r for c, r in info["2026-11"].items() if r["plan"] == "Pro"}
    paid_ok = defaultdict(list)
    for p in pays:
        if p["result"] == "paid" and p["payment_id"] not in refunded_ids:
            paid_ok[p["customer_id"]].append(p["date"])
    paying = []
    for c, r in nov.items():
        ds = paid_ok.get(c, [])
        if r["billing_interval"] == "month":
            ok = any(d.startswith("2026-11") for d in ds)
        else:
            ok = any("2025-12-01" <= d <= "2026-11-30" for d in ds)
        if ok:
            paying.append(c)
    arpa = sum(mrr["2026-11"][c] for c in paying) / len(paying)
    rates = []
    for a, b in [("2026-05", "2026-06"), ("2026-06", "2026-07"), ("2026-07", "2026-08"),
                 ("2026-08", "2026-09"), ("2026-09", "2026-10"), ("2026-10", "2026-11")]:
        pro = [c for c, r in info[a].items() if r["plan"] == "Pro"]
        lost = [c for c in pro if c not in mrr[b]]
        rates.append(len(lost) / len(pro))
    churn = sum(rates) / len(rates)
    return {"pro_in_snapshot": len(nov), "paying_now": len(paying), "arpa": round(arpa, 2),
            "monthly_churn": r4(churn), "ltv": round(arpa * 0.75 / churn, 2)}


def e5():
    def rev(price, c):
        return sum(price * (1 - c) ** t for t in range(12))
    target = rev(79, 0.035)
    lo, hi = 0.035, 0.5
    for _ in range(200):
        mid = (lo + hi) / 2
        if rev(79 * 1.15, mid) >= target:
            lo = mid
        else:
            hi = mid
    return {"max_monthly_churn_pct": round(lo * 100, 2), "baseline_12m_revenue": round(target, 2)}


def e6():
    out = {}
    agg = defaultdict(lambda: {"mrr": 0.0, "cost": 0.0, "n": 0, "neg": 0})
    for u in usage:
        c = u["customer_id"]
        v = mrr["2026-11"][c]
        cost = int(u["input_tokens"]) / 1e6 * 3 + int(u["output_tokens"]) / 1e6 * 15 + 1.5
        a = agg[u["plan"]]
        a["mrr"] += v
        a["cost"] += cost
        a["n"] += 1
        a["neg"] += cost > v
    for plan, a in sorted(agg.items()):
        out[plan] = {"customers": a["n"], "ai_adjusted_margin_pct": round((a["mrr"] - a["cost"]) / a["mrr"] * 100, 2),
                     "share_cost_exceeds_mrr_pct": round(a["neg"] / a["n"] * 100, 2)}
    return out


# ------------------------------------------------------------------ growth
users = {u["user_id"]: datetime.fromisoformat(u["signup_at"]) for u in rows("users.csv")}
raw = rows("events.csv")
seen, events = set(), []
for e in raw:
    key = (e["user_id"], e["event_time"], e["event"])
    if key in seen:
        continue
    seen.add(key)
    events.append((e["user_id"], datetime.fromisoformat(e["event_time"]), e["event"]))
lesson_days = defaultdict(set)
lessons = defaultdict(list)
for u, t, ev in events:
    if ev == "lesson_completed" and t.date() <= LAST_COMPLETE_DAY:
        lesson_days[u].add(t.date())
        lessons[u].append(t)


def cohort(u):
    d = users[u].date()
    return d - timedelta(days=d.weekday())


def g1():
    cohorts = defaultdict(list)
    for u in users:
        cohorts[cohort(u)].append(u)
    per, blended = {}, {}
    tot = defaultdict(lambda: [0, 0, 0])   # N -> [size, nday, unbounded]
    for c, us in sorted(cohorts.items()):
        row = {"size": len(us)}
        for n in (1, 7, 30):
            if c + timedelta(days=6 + n) > LAST_COMPLETE_DAY:
                row[f"d{n}"] = None
                row[f"d{n}_unbounded"] = None
                continue
            nd = sum(1 for u in us if users[u].date() + timedelta(days=n) in lesson_days[u])
            ub = sum(1 for u in us if any(d >= users[u].date() + timedelta(days=n) for d in lesson_days[u]))
            row[f"d{n}"] = r4(nd / len(us))
            row[f"d{n}_unbounded"] = r4(ub / len(us))
            tot[n][0] += len(us)
            tot[n][1] += nd
            tot[n][2] += ub
        per[c.isoformat()] = row
    for n in (1, 7, 30):
        s, nd, ub = tot[n]
        blended[f"d{n}"] = r4(nd / s)
        blended[f"d{n}_unbounded"] = r4(ub / s)
        blended[f"d{n}_users_in_base"] = s
    return {"blended": blended, "cohorts": per}


def g2():
    elig = [u for u in users if users[u].date() + timedelta(days=55) <= LAST_COMPLETE_DAY]
    res = {"eligible_users": len(elig), "thresholds": {}}
    best = None
    for x in range(1, 6):
        a = b = c = d = 0
        for u in elig:
            s = users[u].date()
            cnt = sum(1 for t in lessons[u] if 0 <= (t.date() - s).days <= 6)
            kept = any(49 <= (dd - s).days <= 55 for dd in lesson_days[u])
            reached = cnt >= x
            if reached and kept:
                a += 1
            elif reached:
                b += 1
            elif kept:
                c += 1
            else:
                d += 1
        rr = (a / (a + b)) / (c / (c + d))
        se_rr = math.sqrt(1 / a - 1 / (a + b) + 1 / c - 1 / (c + d))
        orr = (a * d) / (b * c)
        se_or = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
        phi = (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
        row = {"reached": a + b, "not_reached": c + d, "a_reached_kept": a, "b_reached_lost": b, "c_not_kept": c, "d_not_lost": d,
               "risk_ratio": r4(rr), "rr_ci95": [r4(math.exp(math.log(rr) - 1.96 * se_rr)), r4(math.exp(math.log(rr) + 1.96 * se_rr))],
               "odds_ratio": r4(orr), "or_ci95": [r4(math.exp(math.log(orr) - 1.96 * se_or)), r4(math.exp(math.log(orr) + 1.96 * se_or))],
               "ppv": r4(a / (a + b)), "npv": r4(d / (c + d)), "phi": r4(phi)}
        res["thresholds"][x] = row
        if a + b >= 30 and c + d >= 30 and (best is None or phi > res["thresholds"][best]["phi"]):
            best = x
    res["best_x"] = best
    # what an analyst gets without excluding too-young users and without de-duplicating
    return res


def g3():
    active = defaultdict(set)
    nles = defaultdict(int)
    for u, t, ev in events:
        if ev == "lesson_completed" and t.date() <= LAST_COMPLETE_DAY:
            m = t.strftime("%Y-%m")
            active[m].add(u)
            nles[m] += 1
    ever = set()
    out = {}
    prev = set()
    for m in ["2026-06", "2026-07", "2026-08", "2026-09", "2026-10"]:
        cur = active[m]
        new = cur - ever
        retained = cur & prev
        resurrected = (cur - prev) & ever
        churned = prev - cur
        qr = (len(new) + len(resurrected)) / len(churned) if churned else None
        out[m] = {"active": len(cur), "new": len(new), "retained": len(retained), "resurrected": len(resurrected),
                  "churned": len(churned), "quick_ratio": r4(qr), "lessons_per_active": r4(nles[m] / len(cur))}
        ever |= cur
        prev = cur
    raw_aug = sum(1 for e in raw if e["event"] == "lesson_completed" and e["event_time"].startswith("2026-08"))
    out["note"] = {"aug_lessons_without_dedup": raw_aug, "aug_lessons_dedup": nles["2026-08"]}
    return out


def g4():
    by_user = defaultdict(list)
    for u, t, ev in events:
        by_user[u].append((t, ev))
    sep = [u for u in users if users[u].strftime("%Y-%m") == "2026-09"]
    s1 = s2 = s3 = s4 = 0
    for u in sep:
        t0 = users[u]
        lim = t0 + timedelta(hours=168)
        evs = sorted(by_user[u])
        s1 += 1
        prof = next((t for t, e in evs if e == "profile_completed" and t0 < t <= lim), None)
        if not prof:
            continue
        s2 += 1
        les = next((t for t, e in evs if e == "lesson_completed" and prof < t <= lim), None)
        if not les:
            continue
        s3 += 1
        if any(e == "session_start" and t > les and t.date() > les.date() and t <= lim for t, e in evs):
            s4 += 1
    return {"signed_up": s1, "profile": s2, "lesson": s3, "return_session": s4,
            "conv_profile": r4(s2 / s1), "conv_lesson": r4(s3 / s2), "conv_return": r4(s4 / s3), "overall": r4(s4 / s1)}


def g5():
    start = LAST_COMPLETE_DAY - timedelta(days=27)
    pop = {}
    for u, sd in users.items():
        if sd.date() < start:  # eligible = signed up before the window starts (retention skill rule)
            days = {d for d in lesson_days[u] if start <= d <= LAST_COMPLETE_DAY}
            if days:
                pop[u] = len(days)
    hist = defaultdict(int)
    for v in pop.values():
        hist[v] += 1
    n = len(pop)
    cas = sum(1 for v in pop.values() if v <= 3)
    core = sum(1 for v in pop.values() if 4 <= v <= 11)
    power = sum(1 for v in pop.values() if v >= 12)
    return {"window": [start.isoformat(), LAST_COMPLETE_DAY.isoformat()], "users": n,
            "histogram": dict(sorted(hist.items())), "casual_pct": round(cas / n * 100, 2),
            "core_pct": round(core / n * 100, 2), "power_pct": round(power / n * 100, 2)}


def g6():
    wau = {0: 1000.0}
    activated = {}
    for t in range(1, 9):
        signups = 200 + wau[t - 1] * 0.3 * 0.10
        activated[t] = signups * 0.6
        existing = 1000 * 0.92 ** t
        cohorts = sum(activated[c] * (0.35 + 0.65 * 0.7 ** (t - c)) for c in range(1, t + 1))
        wau[t] = existing + cohorts
    return {f"week_{t}": round(wau[t], 2) for t in range(1, 9)}


def main():
    ans = {"E1": e1(), "E2": e2(), "E3": e3(), "E4": e4(), "E5": e5(), "E6": e6(),
           "G1": g1(), "G2": g2(), "G3": g3(), "G4": g4(), "G5": g5(), "G6": g6()}
    OUT.mkdir(exist_ok=True)
    (OUT / "answers.json").write_text(json.dumps(ans, indent=1, default=str), encoding="utf-8")
    lines = ["# Premise test answer key", "", "Generated by `answer_key.py` from `data/`. Do not place in the agent's run folder.", ""]
    for k, v in ans.items():
        shown = {kk: vv for kk, vv in v.items() if kk != "cohorts"} if isinstance(v, dict) else v
        lines += [f"## {k}", "", "```json", json.dumps(shown, indent=1, default=str), "```", ""]
    (OUT / "answers.md").write_text("\n".join(lines), encoding="utf-8")
    for k, v in ans.items():
        shown = {kk: vv for kk, vv in v.items() if kk not in ("cohorts", "thresholds")} if isinstance(v, dict) else v
        print(k, json.dumps(shown, default=str)[:400])


if __name__ == "__main__":
    main()
