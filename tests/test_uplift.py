"""Can the pipeline find an effect when there is one, and stay quiet when there is none?"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from uplift import cross_fit, difference, dr_scores


def world(n, personal, seed=0):
    rng = np.random.default_rng(seed)
    X = pd.DataFrame({"a": rng.normal(size=n), "b": rng.integers(0, 2, n), "c": rng.normal(size=n)})
    p = np.column_stack([np.full(n, .10), np.full(n, .17), np.full(n, .17)])
    if personal:  # arm 1 suits b=1, arm 2 suits b=0
        p[:, 1] += np.where(X.b == 1, .04, -.04); p[:, 2] += np.where(X.b == 0, .04, -.04)
    w = rng.integers(0, 3, n)
    return X, w, (rng.random(n) < p[np.arange(n), w]).astype(float), p


def test_finds_planted_personalisation():
    X, w, y, p = world(40000, True)
    s, tau, _ = cross_fit(X, w, y)
    best = 1 + tau.argmax(1)
    d, se = difference(s, best, np.ones(len(y), int))
    assert d / se > 5 and abs(d - .04) < 4 * se          # true gain is 4 points
    assert (best == np.where(X.b == 1, 1, 2)).mean() > .95


def test_no_false_gain_without_personalisation():
    X, w, y, _ = world(40000, False, seed=1)
    s, tau, _ = cross_fit(X, w, y)
    d, se = difference(s, 1 + tau.argmax(1), np.ones(len(y), int))
    assert abs(d / se) < 3


def test_scores_are_unbiased_even_with_a_wrong_outcome_model():
    X, w, y, p = world(200000, True, seed=2)
    s = dr_scores(np.full((len(y), 3), .5), w, y, np.bincount(w) / len(w))
    assert np.allclose(s.mean(0), p.mean(0), atol=.006)
