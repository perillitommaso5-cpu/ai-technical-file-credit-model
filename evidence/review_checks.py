"""E-06: exploratory checks run during the technical review of the file.

They use no pass/fail thresholds: they were designed after the test campaigns,
so they inform risks and actions but do not change the outcome of T-01 to T-13.

Run from this folder: python review_checks.py
"""
import contextlib
import io

import numpy as np
from sklearn.base import clone
from sklearn.model_selection import StratifiedKFold, cross_val_predict

with contextlib.redirect_stdout(io.StringIO()):
    from verification import X, X_test, data, make_pipeline, model, pred, y, y_test  # noqa: F401
    from verification import LogisticRegression, OneHotEncoder, StandardScaler
    from verification import make_column_selector, make_column_transformer, train_test_split

rng = np.random.default_rng(0)
yt = y_test.values
groups = data.loc[X_test.index]
sex, race, age = groups["sex"].values, groups["race"].values, groups["age"].values


def recall(p, t, mask):
    return p[mask & (t == 1)].mean() * 100


def gap_ci(p, t, a, b, runs=2000):
    """Recall gap a-b in points, with a 95% bootstrap interval."""
    pa, pb = p[a & (t == 1)], p[b & (t == 1)]
    diffs = [rng.choice(pa, len(pa)).mean() - rng.choice(pb, len(pb)).mean() for _ in range(runs)]
    low, high = np.percentile(diffs, [2.5, 97.5]) * 100
    return f"{(pa.mean() - pb.mean()) * 100:+.1f} (95% interval {low:+.1f} to {high:+.1f})"


print("1. Recall gaps, original test set")
print("   men - women:  ", gap_ci(pred, yt, sex == "Male", sex == "Female"))
print("   White - Black:", gap_ci(pred, yt, race == "White", race == "Black"))
print("   Asian - Black:", gap_ci(pred, yt, race == "Asian-Pac-Islander", race == "Black"))

cv = StratifiedKFold(5, shuffle=True, random_state=42)
oof = cross_val_predict(clone(model), X, y, cv=cv)
t, s_all, r_all, a_all = y.values, data["sex"].values, data["race"].values, data["age"].values
print("\n2. Same gaps, 5-fold cross-validation on all 48,842 people")
print(f"   overall recall {recall(oof, t, t == 1):.1f}")
print("   men - women:  ", gap_ci(oof, t, s_all == "Male", s_all == "Female"))
print("   White - Black:", gap_ci(oof, t, r_all == "White", r_all == "Black"))
print("   Asian - Black:", gap_ci(oof, t, r_all == "Asian-Pac-Islander", r_all == "Black"))

print("\n3. Age bands and combined groups, cross-validation")
for low, high in [(17, 24), (25, 34), (35, 44), (45, 54), (55, 64), (65, 99)]:
    m = (a_all >= low) & (a_all <= high)
    print(f"   age {low}-{high}: {m.sum()} people, {t[m].sum()} high income, recall {recall(oof, t, m):.1f}, "
          f"selection rate {oof[m].mean():.1%}, high income in data {t[m].mean():.1%}")
print("   45-54 minus 25-34:", gap_ci(oof, t, (a_all >= 45) & (a_all <= 54), (a_all >= 25) & (a_all <= 34)))
for s in ["Male", "Female"]:
    for r in ["White", "Black"]:
        m = (s_all == s) & (r_all == r)
        print(f"   {r} {s}: {t[m].sum()} high income, recall {recall(oof, t, m):.1f}")

print("\n4. Removing columns (original split)")
for drop in [[], ["fnlwgt"], ["relationship"], ["marital-status"], ["relationship", "marital-status"]]:
    A, B, ya, yb = train_test_split(X.drop(columns=drop), y, test_size=0.3, random_state=42, stratify=y)
    p, tb = clone(model).fit(A, ya).predict(B), yb.values
    f, w = p[sex == "Female"].mean(), p[sex == "Male"].mean()
    print(f"   without {drop or 'nothing'}: recall {recall(p, tb, tb == 1):.1f}, men-women gap "
          f"{recall(p, tb, sex == 'Male') - recall(p, tb, sex == 'Female'):.1f}, "
          f"selection rate ratio {f / w:.2f}, decisions changed {(p != pred).mean():.2%}")

prob = model.predict_proba(X_test)[:, 1]
print("\n5. Decision threshold")
for th in [0.5, 0.4, 0.3]:
    p = (prob >= th).astype(int)
    print(f"   {th:.0%}: recall {recall(p, yt, yt == 1):.1f}, precision {yt[p == 1].mean() * 100:.1f}, "
          f"men-women gap {recall(p, yt, sex == 'Male') - recall(p, yt, sex == 'Female'):.1f}")

band = (prob >= 0.4) & (prob < 0.6)
fn, fp = (pred == 0) & (yt == 1), (pred == 1) & (yt == 0)
print(f"\n6. Band 40-60%: {band.sum()} cases ({band.mean():.1%}), holds {(band & fn).sum()} of {fn.sum()} "
      f"false negatives and {(band & fp).sum()} of {fp.sum()} false positives")

cg = X["capital-gain"]
small = (cg > 0) & (cg < 3000)
print(f"\n7. Capital gains between 1 and 2,999: {small.sum()} people, {y[small].sum()} with high income")
Z = X_test.copy()
Z.loc[Z["capital-gain"] == 0, "capital-gain"] = 1670
print(f"   declaring 1,670 instead of 0 turns {((model.predict(Z) == 1) & (pred == 0)).sum()} test decisions into yes")
