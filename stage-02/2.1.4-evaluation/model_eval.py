# Topic: 2.1.4 Evaluation
# Run: uv run stage-02/2.1.4-evaluation/model_eval.py
# Use case: check if a cancellation model is really good (the accuracy trap)
# No API, no key needed. Needs: uv add scikit-learn numpy

import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split

rng = np.random.default_rng(3)
n = 2000
lead = rng.integers(0, 120, n)
prev = rng.integers(0, 4, n)
X = np.column_stack([lead, prev])
# Only about 10% of bookings cancel => imbalanced data
score = 0.02 * lead + 1.2 * prev - 5.2 + rng.normal(0, 0.7, n)
y = (score > 0).astype(int)
print(f"Cancel rate in data: {y.mean():.0%}")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=3)

# Baseline: always say "not cancelled". Looks good, but is useless.
dummy = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
print(f"Dummy accuracy     : {dummy.score(X_test, y_test):.2f}  <- the accuracy trap")

# Real model
model = LogisticRegression(max_iter=1000, class_weight="balanced").fit(X_train, y_train)
pred = model.predict(X_test)
print("Confusion matrix [[TN FP] [FN TP]]:\n", confusion_matrix(y_test, pred))
print(classification_report(y_test, pred, target_names=["stayed", "cancelled"], digits=2))

# AUC looks at ranking quality, not one fixed threshold
auc = roc_auc_score(y_test, model.predict_proba(X_test)[:, 1])
print(f"ROC AUC            : {auc:.2f}")

# Cross-validation: 5 different train/test splits, so the score is not luck
cv = cross_val_score(model, X, y, cv=5, scoring="f1")
print(f"5-fold F1          : {cv.mean():.2f} (+/- {cv.std():.2f})")
