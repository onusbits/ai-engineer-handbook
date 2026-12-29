# Topic: 2.1.3 Features
# Run: uv run stage-02/2.1.3-features/prepare_features.py
# Use case: turn a messy hotel booking table into clean numbers a model can use
# No API, no key needed. Needs: uv add scikit-learn pandas numpy

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

rng = np.random.default_rng(1)
n = 600
df = pd.DataFrame({
    "lead_days": rng.integers(0, 120, n).astype(float),
    "room_type": rng.choice(["single", "double", "suite"], n),   # text column
    "price": rng.integers(2000, 9000, n).astype(float),
    "prev_cancels": rng.integers(0, 4, n),
})
df.loc[rng.choice(n, 40, replace=False), "lead_days"] = np.nan   # missing values
noise = rng.normal(0, 1.2, n)  # real data is never perfectly clean
df["cancelled"] = ((df["lead_days"].fillna(60) * 0.03 + df["prev_cancels"] * 0.9 - 3 + noise) > 0).astype(int)

# Feature engineering: make a NEW column that carries more meaning
df["price_per_lead_day"] = df["price"] / (df["lead_days"].fillna(60) + 1)

X = df.drop(columns="cancelled")
y = df["cancelled"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

numeric = ["lead_days", "price", "prev_cancels", "price_per_lead_day"]
text = ["room_type"]

# Each column type gets its own cleaning steps
prep = ColumnTransformer([
    ("num", Pipeline([("fill", SimpleImputer(strategy="median")),   # fill missing
                      ("scale", StandardScaler())]), numeric),      # same scale
    ("cat", OneHotEncoder(handle_unknown="ignore"), text),          # text -> 0/1 columns
])

# Pipeline = prep + model in ONE object. Fit on train only, so no test data leaks in.
model = Pipeline([("prep", prep), ("clf", LogisticRegression(max_iter=1000))])
model.fit(X_train, y_train)

print("Columns after prep :", list(prep.fit(X_train).get_feature_names_out()))
print("Test accuracy      :", round(model.score(X_test, y_test), 2))
print("Missing in test    :", int(X_test["lead_days"].isna().sum()), "(pipeline handles them)")
