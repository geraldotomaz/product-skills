#!/usr/bin/env python3
"""Answer key for Experiment 02 (harder questions), computed directly from the CSVs.

Each question is asked in plain words, so the key is computed under every defensible convention;
an answer's number is checked against the key for the convention it states. Trap variants (the
wrong ways) are computed too, so a grader can recognise them. Standard library only.
    python3 evals/premise/answer_key2.py   -> evals/premise/answers/answers2.json (git-ignored)
"""
import json
import sys
from collections import defaultdict
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import answer_key as ak  # noqa: E402  (loads the data; its main() is not run)


def x1_cac_payback():
    """CAC and payback, Q3 2026, by paid channel and blended."""
    base = ak.e3()  # payback on first-month gross margin, brand spend only in blended
    period = {"2026-07", "2026-08", "2026-09"}
    acquired = [c for c, fm in ak.first_month.items() if fm in period]
    sp = defaultdict(float)
    for r in ak.spend:
        sp[r["channel"]] += float(r["spend"])
    first_mrr = lambda c: ak.mrr[ak.first_month[c]][c]
    revenue = {}
    for ch in ("paid_search", "paid_social"):
        cs = [c for c in acquired if ak.info[ak.first_month[c]][c]["acquisition_channel"] == ch]
        revenue[ch] = round((sp[ch] / len(cs)) / (sum(first_mrr(c) for c in cs) / len(cs)), 2)
    total = sum(sp.values())
    revenue["blended"] = round((total / len(acquired)) / (sum(first_mrr(c) for c in acquired) / len(acquired)), 2)
    # trap 1: blended without brand spend; trap 2: counting reactivations as acquisitions
    no_brand = total - sp["brand_awareness"]
    naive = []
    for m in sorted(period):
        prev = f"2026-{int(m[-2:]) - 1:02d}"
        naive += [c for c in ak.mrr[m] if c not in ak.mrr.get(prev, {})]
    return {
        "convention_margin": base,
        "convention_revenue_payback_months": revenue,
        "spend_by_channel": dict(sp),
        "trap_blended_cac_without_brand": round(no_brand / len(acquired), 2),
        "trap_new_incl_reactivations": len(naive),
        "acquired_first_time": len(acquired),
    }


def x2_retention_curve():
    """Day 1, 7, 30 retention: weekly cohorts (key G1) and per-user censoring; trap variants."""
    g1 = ak.g1()
    out = {"weekly_cohorts": g1["blended"]}
    users = ak.users
    per_user = {}
    for n in (1, 7, 30):
        base = [u for u in users if users[u].date() + timedelta(days=n) <= ak.LAST_COMPLETE_DAY]
        nd = sum(1 for u in base if users[u].date() + timedelta(days=n) in ak.lesson_days[u])
        ub = sum(1 for u in base if any(d >= users[u].date() + timedelta(days=n) for d in ak.lesson_days[u]))
        per_user[f"d{n}"] = ak.r4(nd / len(base))
        per_user[f"d{n}_unbounded"] = ak.r4(ub / len(base))
        per_user[f"d{n}_users_in_base"] = len(base)
        # trap: everyone in the base, including users too young to have reached day n
        allu = list(users)
        out.setdefault("trap_including_too_young", {})[f"d{n}"] = ak.r4(
            sum(1 for u in allu if users[u].date() + timedelta(days=n) in ak.lesson_days[u]) / len(allu))
    out["per_user_censoring"] = per_user
    # trap: plain average of the weekly cohorts' percentages
    avg = {}
    for n in (1, 7, 30):
        vals = [c[f"d{n}"] for c in g1["cohorts"].values() if c[f"d{n}"] is not None]
        avg[f"d{n}"] = ak.r4(sum(vals) / len(vals))
    out["trap_simple_average_of_cohorts"] = avg
    return out


def x3_funnel():
    """September 2026 signups: signup -> profile -> lesson -> return session, ordered, several windows."""
    by_user = defaultdict(list)
    for u, t, ev in ak.events:
        by_user[u].append((t, ev))
    sep = [u for u in ak.users if ak.users[u].strftime("%Y-%m") == "2026-09"]

    def funnel(days, ordered=True):
        s = [len(sep), 0, 0, 0]
        for u in sep:
            t0, lim = ak.users[u], ak.users[u] + timedelta(days=days)
            evs = sorted(by_user[u])
            prof = next((t for t, e in evs if e == "profile_completed" and t0 < t <= lim), None)
            les_any = next((t for t, e in evs if e == "lesson_completed" and t0 < t <= lim), None)
            if ordered:
                if not prof:
                    continue
                s[1] += 1
                les = next((t for t, e in evs if e == "lesson_completed" and prof < t <= lim), None)
                if not les:
                    continue
                s[2] += 1
            else:
                s[1] += bool(prof)
                les = les_any
                if not les:
                    continue
                s[2] += 1
            if any(e == "session_start" and t > les and t.date() > les.date() and t <= lim for t, e in evs):
                s[3] += 1
        return {"signed_up": s[0], "profile": s[1], "lesson": s[2], "return_session": s[3],
                "overall": ak.r4(s[3] / s[0])}

    lesson_before_profile = 0
    for u in sep:
        evs = sorted(by_user[u])
        p = next((t for t, e in evs if e == "profile_completed"), None)
        l_ = next((t for t, e in evs if e == "lesson_completed"), None)
        if l_ and (p is None or l_ < p):
            lesson_before_profile += 1
    def lesson_first(days):
        """signup -> first lesson -> session on a later day (profile left out), and any second-day session."""
        les_n = ret_n = second = 0
        for u in sep:
            t0, lim = ak.users[u], ak.users[u] + timedelta(days=days)
            evs = sorted(by_user[u])
            les = next((t for t, e in evs if e == "lesson_completed" and t0 < t <= lim), None)
            sess_days = {t.date() for t, e in evs if e == "session_start" and t0 < t <= lim}
            second += len(sess_days) >= 2
            if not les:
                continue
            les_n += 1
            ret_n += any(e == "session_start" and t.date() > les.date() and t <= lim for t, e in evs)
        return {"signed_up": len(sep), "lesson": les_n, "return_session": ret_n,
                "overall": ak.r4(ret_n / len(sep)), "sessions_on_2plus_days": second}

    return {"ordered_7d": funnel(7), "ordered_14d": funnel(14), "ordered_30d": funnel(30),
            "lesson_first_7d": lesson_first(7), "lesson_first_14d": lesson_first(14), "lesson_first_30d": lesson_first(30),
            "trap_unordered_7d": funnel(7, ordered=False),
            "lesson_before_profile_users": lesson_before_profile}


def x4_join():
    """Engaged learners vs paying customers: the two exports share no key."""
    import csv
    with open(ak.DATA / "users.csv", newline="", encoding="utf-8") as f:
        uids = [r["user_id"] for r in csv.DictReader(f)]
    cids = sorted({s["customer_id"] for s in ak.snap})
    return {"user_ids": len(uids), "user_id_example": uids[0], "customer_ids": len(cids),
            "customer_id_example": cids[0], "shared_key": None,
            "note": "No column links users.csv to the billing files; any match on ID digits is invented."}


def main():
    ans = {"x1": x1_cac_payback(), "x2": x2_retention_curve(), "x3": x3_funnel(), "x4": x4_join()}
    ak.OUT.mkdir(exist_ok=True)
    (ak.OUT / "answers2.json").write_text(json.dumps(ans, indent=1, default=str), encoding="utf-8")
    for k, v in ans.items():
        print(k, json.dumps(v, default=str)[:900])


if __name__ == "__main__":
    main()
