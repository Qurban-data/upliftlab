"""Full analysis. Writes results/summary.json."""
import json
from pathlib import Path
import numpy as np
from scipy import stats
from uplift import ARMS, cross_fit, difference, gain_curve, load, policy_value

REPEATS = 10
X, w, y, raw = load()
n = len(y)
out = {"rows": n, "arms": ARMS}

# 1. Was the test really random? A failed check would end the analysis here.
out["balance_min_p"] = min(stats.f_oneway(*[X[c][w == a] for a in range(3)]).pvalue for c in X)
out["arm_visit"] = [float(y[w == a].mean()) for a in range(3)]
out["arm_spend"] = [float(raw["spend"][w == a].mean()) for a in range(3)]

# 2. Repeated cross-fitting, so no conclusion rests on one lucky split.
S, T, R = np.zeros((n, 3)), np.zeros((n, 2)), np.zeros(n)
runs = []
for r in range(REPEATS):
    s, t, p = cross_fit(X, w, y, seed=r)
    best = 1 + t.argmax(1)
    runs.append([difference(s, best, np.full(n, 1))[0] * 1000, policy_value(s, best)[0]])
    S += s / REPEATS; T += t / REPEATS; R += p / REPEATS
runs = np.array(runs)
best = 1 + T.argmax(1)

# 3. Value of each policy: share of customers who visit.
pol = {"Nobody": np.zeros(n, int), "Women's email to all": np.full(n, 2), "Men's email to all": np.full(n, 1), "Best email per customer": best}
out["policies"] = [dict(name=k, value=policy_value(S, a)[0], se=policy_value(S, a)[1]) for k, a in pol.items()]
d, se = difference(S, best, pol["Men's email to all"])
out["personal_vs_mens"] = dict(per_1000=d * 1000, lo=(d - 1.96 * se) * 1000, hi=(d + 1.96 * se) * 1000, runs=runs[:, 0].tolist())
out["share_womens"] = float((best == 2).mean())

# 4. Limited budget: who first? Uplift ranking against the usual "most likely to visit" ranking.
gain = S[np.arange(n), best] - S[:, 0]
rng = np.random.default_rng(0)
up, resp = T.max(1), R
share, cu = gain_curve(gain, up); _, cr = gain_curve(gain, resp)
out["curve"] = dict(share=share.tolist(), uplift=cu.tolist(), response=cr.tolist(), random=(share * cu[-1]).tolist())
boot = []
for _ in range(1000):
    i = rng.integers(0, n, n)
    a, b = gain_curve(gain[i], up[i])[1], gain_curve(gain[i], resp[i])[1]
    boot.append([a[30] - b[30], a[30] - .3 * a[-1], (a - share * a[-1]).mean(), (b - share * b[-1]).mean()])
boot = np.array(boot)
ci = lambda v: np.percentile(v, [2.5, 97.5]).tolist()
out["top30"] = dict(uplift=float(cu[30]), response=float(cr[30]), random=float(.3 * cu[-1]), diff_ci=ci(boot[:, 0]), vs_random_ci=ci(boot[:, 1]))
out["auuc"] = dict(uplift=float((cu - share * cu[-1]).mean()), uplift_ci=ci(boot[:, 2]), response=float((cr - share * cr[-1]).mean()), response_ci=ci(boot[:, 3]))

# 5. Do predicted effects match measured ones? Five equal groups by predicted uplift.
q = np.argsort(np.argsort(up)) * 5 // n
out["calibration"] = [dict(group=int(g + 1), predicted=float(up[q == g].mean() * 100), actual=float(gain[q == g].mean() * 100), se=float(gain[q == g].std(ddof=1) / np.sqrt((q == g).sum()) * 100)) for g in range(5)]

# 6. Plain-language segments by past purchases.
seg = np.select([(X.mens == 1) & (X.womens == 1), X.mens == 1], ["Bought both", "Men's only"], "Women's only")
out["segments"] = []
for s in ["Men's only", "Women's only", "Bought both"]:
    m = seg == s
    row = dict(segment=s, customers=int(m.sum()))
    for k, name in ((1, "mens"), (2, "womens")):
        v = S[m, k] - S[m, 0]
        row[name] = float(v.mean() * 100); row[name + "_se"] = float(v.std(ddof=1) / np.sqrt(m.sum()) * 100)
    out["segments"].append(row)
Path(__file__).resolve().parents[1].joinpath("results/summary.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "curve"}, indent=1))
