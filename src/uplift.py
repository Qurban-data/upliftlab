"""Doubly robust uplift estimation and policy evaluation for a three-arm randomised email test."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.model_selection import StratifiedKFold

ARMS = ["No E-Mail", "Mens E-Mail", "Womens E-Mail"]
DATA = Path(__file__).resolve().parents[1] / "data" / "hillstrom.csv"


def load(path=DATA):
    """Return features X, arm index w (0 = control) and binary visit outcome y."""
    d = pd.read_csv(path)
    X = pd.DataFrame({
        "recency": d["recency"], "history": np.log1p(d["history"]), "mens": d["mens"], "womens": d["womens"],
        "newbie": d["newbie"], "rural": (d["zip_code"] == "Rural").astype(int), "urban": (d["zip_code"] == "Urban").astype(int),
        "phone": d["channel"].isin(["Phone", "Multichannel"]).astype(int), "web": d["channel"].isin(["Web", "Multichannel"]).astype(int),
    })
    return X, d["segment"].map({a: i for i, a in enumerate(ARMS)}).to_numpy(), d["visit"].to_numpy(float), d


def outcome_model(seed):
    return HistGradientBoostingClassifier(max_iter=120, learning_rate=0.05, max_leaf_nodes=8, min_samples_leaf=200, l2_regularization=5, random_state=seed)


def effect_model(seed):
    return HistGradientBoostingRegressor(max_iter=80, learning_rate=0.04, max_leaf_nodes=6, min_samples_leaf=800, l2_regularization=20, random_state=seed)


def dr_scores(mu, w, y, e):
    """AIPW score for every person and arm. Its mean is an unbiased estimate of the arm's average outcome."""
    s = mu.copy()
    for a in range(mu.shape[1]):
        hit = w == a
        s[hit, a] += (y[hit] - mu[hit, a]) / e[a]
    return s


def fit_mu(X, w, y, X_new, seed):
    return np.column_stack([outcome_model(seed).fit(X[w == a], y[w == a]).predict_proba(X_new)[:, 1] for a in range(3)])


def cross_fit(X, w, y, seed=0, folds=5):
    """Out-of-fold scores, effects and response propensity. No row is scored by a model that saw it.

    Outer folds separate policy learning from evaluation; an inner split keeps the pseudo-outcomes honest.
    """
    n, e = len(y), np.bincount(w) / len(w)
    scores, tau, response = np.zeros((n, 3)), np.zeros((n, 2)), np.zeros(n)
    strata = w * 2 + y.astype(int)
    for tr, te in StratifiedKFold(folds, shuffle=True, random_state=seed).split(X, strata):
        Xtr, wtr, ytr = X.iloc[tr], w[tr], y[tr]
        scores[te] = dr_scores(fit_mu(Xtr, wtr, ytr, X.iloc[te], seed), w[te], y[te], e)
        inner = np.zeros((len(tr), 3))
        for a, b in StratifiedKFold(2, shuffle=True, random_state=seed + 1).split(Xtr, strata[tr]):
            inner[b] = dr_scores(fit_mu(Xtr.iloc[a], wtr[a], ytr[a], Xtr.iloc[b], seed), wtr[b], ytr[b], e)
        for k in (1, 2):
            tau[te, k - 1] = effect_model(seed).fit(Xtr, inner[:, k] - inner[:, 0]).predict(X.iloc[te])
        response[te] = outcome_model(seed).fit(Xtr, ytr).predict_proba(X.iloc[te])[:, 1]
    return scores, tau, response


def policy_value(scores, action):
    v = scores[np.arange(len(action)), action]
    return v.mean(), v.std(ddof=1) / np.sqrt(len(v))


def difference(scores, a, b):
    """Paired comparison of two policies on the same people: far tighter than comparing two intervals."""
    i = np.arange(len(a))
    d = scores[i, a] - scores[i, b]
    return d.mean(), d.std(ddof=1) / np.sqrt(len(d))


def gain_curve(gain, rank, points=101):
    """Extra visits per 1,000 customers when only the top share of `rank` is emailed."""
    order = np.argsort(-rank, kind="stable")
    c = np.concatenate([[0], np.cumsum(gain[order])]) / len(gain) * 1000
    share = np.linspace(0, 1, points)
    return share, c[np.round(share * len(gain)).astype(int)]
