# Topic: 2.1.5 Model serving (step 1: train and save)
# Run: uv run stage-02/2.1.5-serving/train_save.py
# Use case: train the cancellation model once, save it to a file, load it anywhere
# No API, no key needed. Needs: uv add scikit-learn joblib numpy

from pathlib import Path

import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

MODEL_PATH = Path(__file__).parent / "cancel_model.joblib"  # saved next to this file

rng = np.random.default_rng(42)
lead_days = rng.integers(0, 120, 1000)
prev_cancels = rng.integers(0, 4, 1000)
X = np.column_stack([lead_days, prev_cancels])
y = ((0.03 * lead_days + 0.9 * prev_cancels - 3 + rng.normal(0, 0.8, 1000)) > 0).astype(int)

# Scaler + model in ONE pipeline, so serving applies the same steps as training
model = Pipeline([("scale", StandardScaler()), ("clf", LogisticRegression())]).fit(X, y)

joblib.dump(model, MODEL_PATH)  # save
print("Saved:", MODEL_PATH.name, f"({MODEL_PATH.stat().st_size} bytes)")

loaded = joblib.load(MODEL_PATH)  # load: this is what the API does at startup
print("Loaded model predicts:", int(loaded.predict([[100, 2]])[0]), "(100 days ahead, 2 past cancels)")
