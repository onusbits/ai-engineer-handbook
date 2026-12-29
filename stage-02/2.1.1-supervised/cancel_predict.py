# Topic: 2.1.1 Supervised ML
# Run: uv run stage-02/2.1.1-supervised/cancel_predict.py
# Use case: predict if a hotel booking will be cancelled, and predict a room price
# No API, no key needed. Needs: uv add scikit-learn numpy

import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

rng = np.random.default_rng(42)  # fixed seed = same data every run


def make_bookings(n: int = 1000):
    """Fake hotel bookings. X = inputs (features), y = the answer (label)."""
    lead_days = rng.integers(0, 120, n)       # days between booking and stay
    prev_cancels = rng.integers(0, 4, n)      # how many times this guest cancelled before
    price = rng.integers(2000, 9000, n)       # room price in rupees
    # Hidden rule: long lead time + past cancels => more cancellations
    score = 0.03 * lead_days + 0.9 * prev_cancels - 3.0 + rng.normal(0, 0.8, n)
    cancelled = (score > 0).astype(int)       # 1 = cancelled, 0 = stayed
    X = np.column_stack([lead_days, prev_cancels, price])
    return X, cancelled


def classification_demo() -> None:
    X, y = make_bookings()
    # Keep 20% data hidden. The model never sees it while learning.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    for model in (LogisticRegression(max_iter=1000), DecisionTreeClassifier(max_depth=4)):
        model.fit(X_train, y_train)            # learning step
        pred = model.predict(X_test)           # predict on unseen data
        acc = accuracy_score(y_test, pred)
        print(f"{type(model).__name__:24s} accuracy = {acc:.2f}")

    new_booking = [[90, 2, 5000]]              # 90 days ahead, cancelled twice before
    print("New booking cancel? (tree) ->", int(model.predict(new_booking)[0]))


def regression_demo() -> None:
    nights = rng.integers(1, 8, 200)
    stars = rng.integers(2, 6, 200)
    # Hidden rule: price depends on nights and stars, plus noise
    price = 1500 * nights + 1200 * stars + rng.normal(0, 300, 200)
    X = np.column_stack([nights, stars])
    model = LinearRegression().fit(X, price)
    mae = mean_absolute_error(price, model.predict(X))
    print(f"Regression: price per night ~ {model.coef_[0]:.0f}, per star ~ {model.coef_[1]:.0f}")
    print(f"Average error (MAE) = Rs {mae:.0f}")
    print("3 nights, 4 stars ->", round(float(model.predict([[3, 4]])[0])))


if __name__ == "__main__":
    classification_demo()
    regression_demo()
