"""Analyse the Cookie Cats gate experiment. Usage: python analysis.py"""
from math import sqrt
from pathlib import Path
from statistics import NormalDist

import duckdb
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
Z = NormalDist()


def two_sided_p(z):
    return 2 * (1 - Z.cdf(abs(z)))


def split_check(n1, n2):
    """Sample ratio mismatch: p-value that a 50/50 split gives these sizes."""
    return two_sided_p((n1 - n2) / sqrt(n1 + n2))


def compare(x1, n1, x2, n2):
    """Difference p2 - p1 with 95% confidence interval and p-value."""
    p1, p2, pool = x1 / n1, x2 / n2, (x1 + x2) / (n1 + n2)
    z = (p2 - p1) / sqrt(pool * (1 - pool) * (1 / n1 + 1 / n2))
    margin = Z.inv_cdf(0.975) * sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    return p2 - p1, p2 - p1 - margin, p2 - p1 + margin, two_sided_p(z)


def main():
    con = duckdb.connect()
    con.read_csv(str(ROOT / "data" / "cookie_cats.csv")).create("players")
    run = lambda name: con.execute((ROOT / "sql" / f"{name}.sql").read_text()).df()
    quality, results, early = run("01_quality"), run("02_results"), run("03_early_players")
    for title, df in [("Quality", quality), ("Results", results), ("Under 30 rounds", early)]:
        print(f"\n== {title}\n{df.to_string(index=False)}")

    a, b = results.iloc[0], results.iloc[1]  # gate_30 (control), gate_40 (variant)
    assert (a["version"], b["version"]) == ("gate_30", "gate_40")
    print(f"\nSplit check: {a['players']:,} vs {b['players']:,}, p={split_check(a['players'], b['players']):.4f}")

    tests = {"Day 1 retention": compare(a["retained_1"], a["players"], b["retained_1"], b["players"]),
             "Day 7 retention": compare(a["retained_7"], a["players"], b["retained_7"], b["players"])}
    e1, e2 = early.iloc[0], early.iloc[1]
    tests["Day 7, under 30 rounds"] = compare(e1["retained_7"], e1["players"], e2["retained_7"], e2["players"])
    # Stress test: suppose the control group lost players, and none of them would have returned.
    tests["Day 7, stress test"] = compare(a["retained_7"], b["players"], b["retained_7"], b["players"])
    print("\n== gate_40 minus gate_30, percentage points")
    for name, (d, lo, hi, p) in tests.items():
        print(f"{name}: {100*d:+.2f} (95% CI {100*lo:+.2f} to {100*hi:+.2f}), p={p:.4f}")

    fig, ax = plt.subplots(figsize=(8, 3.4))
    for i, (d, lo, hi, _) in enumerate(tests.values()):
        ax.plot([100 * lo, 100 * hi], [i, i], color="#2a78d6", lw=2)
        ax.plot(100 * d, i, "o", color="#2a78d6", ms=8)
        ax.annotate(f"{100*d:+.2f}", (100 * d, i), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9)
    ax.axvline(0, color="#888888", lw=1)
    ax.set_yticks(range(len(tests)), tests)
    ax.set_ylim(len(tests) - 0.5, -0.7)
    ax.set_xlabel("Change in retention with gate at level 40 (percentage points, 95% CI)")
    ax.set_title("Moving the gate to level 40 did not improve retention", loc="left")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(left=False)
    fig.tight_layout()
    (ROOT / "output").mkdir(exist_ok=True)
    fig.savefig(ROOT / "output" / "retention_effect.png", dpi=150)


if __name__ == "__main__":
    main()
