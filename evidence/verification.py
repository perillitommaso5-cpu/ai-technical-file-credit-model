"""E-05: rebuilds the model from Projects 1 and 2 and checks two open points.

1. Reproducibility: same confusion matrix in a second environment.
2. Cause of the empty-field effect (R-04) and effect of capital-gain (SEC-01).

Run: pip install pandas scikit-learn && python verification.py
Data: UCI Adult Income, from a public GitHub mirror.
"""
import sys

import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import make_column_selector, make_column_transformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

URL = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/adult-all.csv"
COLUMNS = ["age", "workclass", "fnlwgt", "education", "education-num", "marital-status",
           "occupation", "relationship", "race", "sex", "capital-gain", "capital-loss",
           "hours-per-week", "native-country", "income"]

source = sys.argv[1] if len(sys.argv) > 1 else URL
data = pd.read_csv(source, header=None, names=COLUMNS, na_values="?", skipinitialspace=True)
# The mirror lists the 32,561 original training rows first; fetch_adult lists them last.
data = pd.concat([data.iloc[32561:], data.iloc[:32561]], ignore_index=True)
y = (data.pop("income") == ">50K").astype(int)
for col in data.select_dtypes(exclude="number"):
    data[col] = data[col].astype("category")
X = data.drop(columns=["sex", "race"])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)
model = make_pipeline(
    make_column_transformer(
        (StandardScaler(), make_column_selector(dtype_include="number")),
        (OneHotEncoder(handle_unknown="ignore"), make_column_selector(dtype_exclude="number"))),
    LogisticRegression(max_iter=1000)).fit(X_train, y_train)
pred = model.predict(X_test)

print("Environment: Python", sys.version.split()[0], "| scikit-learn", sklearn.__version__,
      "| pandas", pd.__version__, "| NumPy", np.__version__)
tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
print(f"\n1. Reproducibility\n   TP {tp}  FP {fp}  FN {fn}  TN {tn}")
print(f"   accuracy {accuracy_score(y_test, pred):.1%}  recall {recall_score(y_test, pred):.1%}")

print("\n2. Empty fields (whole dataset)")
for col in ["workclass", "occupation", "native-country"]:
    empty = X[col].isna()
    print(f"   {col}: {empty.sum()} ({empty.mean():.1%}) | high income "
          f"{y[empty].mean():.1%} if empty, {y[~empty].mean():.1%} if filled")
empty = X_train["occupation"].isna()
print(f"   occupation, training set only: {y_train[empty].mean():.1%} if empty, "
      f"{y_train[~empty].mean():.1%} if filled")
print("   occupation empty by sex:",
      {k: f"{v:.1%}" for k, v in X["occupation"].isna().groupby(data["sex"], observed=True).mean().items()})
weights = pd.Series(model[-1].coef_[0], model[0].get_feature_names_out())
print(f"   weight of empty occupation: {weights['onehotencoder__occupation_nan']:+.2f}, "
      f"of Prof-specialty (typical person): {weights['onehotencoder__occupation_Prof-specialty']:+.2f}")


def typical(**changes):
    row = {c: X[c].median() if pd.api.types.is_numeric_dtype(X[c]) else X[c].mode()[0] for c in X}
    row.update({k.replace("_", "-"): v for k, v in changes.items()})
    person = pd.DataFrame([row])
    for c in X:
        person[c] = person[c].astype("float64" if pd.api.types.is_numeric_dtype(X[c]) else X[c].dtype)
    return model.predict_proba(person)[0, 1]


print("\n3. Typical person")
print(f"   base {typical():.0%}, occupation empty {typical(occupation=np.nan):.0%}")
for gain in [1000, 2000, 5000, 10000, 99999]:
    print(f"   capital-gain {gain:>6}: {typical(capital_gain=gain):.0%}")
print("   smallest capital-gain that gives a yes:",
      next(g for g in range(0, 100000, 10) if typical(capital_gain=g) >= 0.5))
