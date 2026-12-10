#!/usr/bin/env python3
"""Size and read a conversion A/B test. Standard library only; prints a short summary.

    python3 ab_test.py size --baseline 0.04 --mde 0.10 --daily 3000 [--arms 2] [--alpha 0.05] [--power 0.8]
    python3 ab_test.py read --a USERS,CONVERSIONS --b USERS,CONVERSIONS [--c ...] [--split 50/50]
                            [--loss-cap 0.001] [--draws 100000] [--seed 1]

`read` checks the sample ratio first, then gives each variant against control A: the lift with a
95% interval (fixed horizon), the chance it beats A, the relative uplift interval and the expected
loss of shipping it (Beta(1, 1) prior, Monte Carlo). Counts must be at the unit of randomization.
"""
import argparse
import math
import random
from statistics import NormalDist

Z = NormalDist()


def size(args):
    p1 = args.baseline
    p2 = p1 * (1 + args.mde)
    comparisons = args.arms - 1
    za = Z.inv_cdf(1 - args.alpha / comparisons / 2)
    zb = Z.inv_cdf(args.power)
    n = math.ceil((za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)
    total = n * args.arms
    print(f"baseline {p1:.2%} -> {p2:.2%} (MDE {args.mde:+.0%} relative), alpha {args.alpha}"
          f"{' / ' + str(comparisons) if comparisons > 1 else ''}, power {args.power:.0%}")
    print(f"users per arm: {n:,}   total: {total:,}")
    if args.daily:
        days = total / args.daily
        weeks = math.ceil(days / 7)
        print(f"at {args.daily:,} eligible a day: {days:.1f} days -> run {weeks} whole weeks ({weeks * 7} days)")
        if weeks > 6:
            print("longer than six weeks: test a bolder change or a higher-traffic step")


def chi2_sf(x, df):
    """Survival function of chi-square for small integer df (series for the regularized gamma)."""
    a, x2 = df / 2, x / 2
    if x2 <= 0:
        return 1.0
    term = total = 1 / a
    k = 1
    while term > 1e-12 * total and k < 1000:
        term *= x2 / (a + k)
        total += term
        k += 1
    lower = total * math.exp(-x2 + a * math.log(x2) - math.lgamma(a))
    return max(0.0, 1 - lower)


def read(args):
    arms = [("A", args.a), ("B", args.b)] + ([("C", args.c)] if args.c else [])
    data = []
    for name, text in arms:
        n, x = (int(v) for v in text.split(","))
        if not 0 <= x <= n or n == 0:
            raise SystemExit(f"arm {name}: conversions must be between 0 and users")
        data.append((name, n, x))
    shares = [float(s) for s in args.split.split("/")] if args.split else [1] * len(data)
    if len(shares) != len(data):
        raise SystemExit("--split needs one share per arm")
    total = sum(n for _, n, _ in data)
    chi2 = sum((n - total * s / sum(shares)) ** 2 / (total * s / sum(shares)) for (_, n, _), s in zip(data, shares))
    p_srm = chi2_sf(chi2, len(data) - 1)
    print("| Arm | Users | Conversions | Rate |\n|---|---|---|---|")
    for name, n, x in data:
        print(f"| {name} | {n:,} | {x:,} | {x / n:.2%} |")
    print(f"\nsample ratio: chi2 {chi2:.2f}, p {p_srm:.4f}", end="  ")
    if p_srm < 0.01:
        print("-> NOT READABLE: the split differs from the plan; fix assignment or tracking, do not report a lift")
        return
    print("-> ok")
    k = len(data) - 1
    zc = Z.inv_cdf(1 - 0.05 / k / 2)
    rng = random.Random(args.seed)
    draws = {name: [rng.betavariate(1 + x, 1 + n - x) for _ in range(args.draws)] for name, n, x in data}
    _, na, xa = data[0]
    pa = xa / na
    for name, n, x in data[1:]:
        pb = x / n
        lift = pb - pa
        se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / n)
        lo, hi = lift - zc * se, lift + zc * se
        pooled = (xa + x) / (na + n)
        z = lift / math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / n))
        p = 2 * (1 - Z.cdf(abs(z)))
        da, db = draws["A"], draws[name]
        beats = sum(b > a for a, b in zip(da, db)) / args.draws
        up = sorted((b - a) / a for a, b in zip(da, db))
        loss_b = sum(max(a - b, 0) for a, b in zip(da, db)) / args.draws
        loss_a = sum(max(b - a, 0) for a, b in zip(da, db)) / args.draws
        label = f"{100 * (1 - 0.05 / k):.1f}%" if k > 1 else "95%"
        verdict = "excludes zero" if lo > 0 or hi < 0 else "includes zero"
        print(f"\n{name} vs A")
        print(f"  fixed horizon: lift {lift * 100:+.2f} pp ({lift / pa:+.1%} relative), {label} interval "
              f"{lo * 100:+.2f} to {hi * 100:+.2f} pp ({verdict}), p {p:.4f}")
        print(f"  Bayesian: chance {name} beats A {beats:.1%}; relative uplift 95% interval "
              f"{up[int(0.025 * len(up))]:+.1%} to {up[int(0.975 * len(up))]:+.1%}")
        print(f"  expected loss: shipping {name} {loss_b * 100:.3f} pp, keeping A {loss_a * 100:.3f} pp")
        if args.loss_cap is not None:
            ok = loss_b < args.loss_cap
            print(f"  loss cap {args.loss_cap * 100:.3f} pp: {'met' if ok else 'not met'} for shipping {name}")
    print("\nThe decision follows the rule written before the test; a person ships it.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("size")
    s.add_argument("--baseline", type=float, required=True)
    s.add_argument("--mde", type=float, required=True, help="relative, e.g. 0.10 for +10%%")
    s.add_argument("--daily", type=int, default=0, help="eligible units per day, all arms")
    s.add_argument("--arms", type=int, default=2)
    s.add_argument("--alpha", type=float, default=0.05)
    s.add_argument("--power", type=float, default=0.8)
    r = sub.add_parser("read")
    r.add_argument("--a", required=True, help="control: USERS,CONVERSIONS")
    r.add_argument("--b", required=True)
    r.add_argument("--c")
    r.add_argument("--split", help="planned shares, e.g. 50/50")
    r.add_argument("--loss-cap", type=float, help="absolute, e.g. 0.001 for 0.1 pp")
    r.add_argument("--draws", type=int, default=100000)
    r.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    if args.cmd == "size" and args.arms < 2:
        raise SystemExit("--arms must be at least 2")
    size(args) if args.cmd == "size" else read(args)


if __name__ == "__main__":
    main()
