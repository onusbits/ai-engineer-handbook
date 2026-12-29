# Topic: 2.2.2 Backpropagation
# Run: uv run stage-02/2.2.2-backprop/backprop_numpy.py
# Use case: a small network LEARNS the discount rule by itself (XOR), with hand-written backprop
# No API, no key needed. Needs: uv add numpy

import numpy as np

rng = np.random.default_rng(0)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# Start with small random weights: 2 inputs -> 4 hidden -> 1 output
W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros((1, 4))
W2, b2 = rng.normal(0, 1, (4, 1)), np.zeros((1, 1))


def forward(X, W1, b1, W2, b2):
    h = sigmoid(X @ W1 + b1)
    out = sigmoid(h @ W2 + b2)
    return h, out


def loss_fn(out):
    return float(np.mean((out - y) ** 2))  # mean squared error


lr = 1.0  # learning rate: size of each step
for epoch in range(5001):
    h, out = forward(X, W1, b1, W2, b2)    # 1. forward pass
    loss = loss_fn(out)                    # 2. how wrong are we?

    # 3. backward pass: chain rule, from the output back to the input
    d_out = 2 * (out - y) / len(X) * out * (1 - out)   # error at output
    dW2 = h.T @ d_out
    db2 = d_out.sum(axis=0, keepdims=True)
    d_h = d_out @ W2.T * h * (1 - h)                   # error pushed back to hidden layer
    dW1 = X.T @ d_h
    db1 = d_h.sum(axis=0, keepdims=True)

    # 4. update: move each weight a little against its gradient
    W1 -= lr * dW1
    b1 -= lr * db1
    W2 -= lr * dW2
    b2 -= lr * db2

    if epoch % 1000 == 0:
        print(f"epoch {epoch:5d}  loss {loss:.4f}")

_, final = forward(X, W1, b1, W2, b2)
print("Predictions:", final.round(2).ravel(), "target:", y.ravel())

# Gradient check: compare our formula with a tiny numeric nudge. They must match.
h, out = forward(X, W1, b1, W2, b2)
d_out = 2 * (out - y) / len(X) * out * (1 - out)
analytic = float((h.T @ d_out)[0, 0])
eps = 1e-5
W2[0, 0] += eps
up = loss_fn(forward(X, W1, b1, W2, b2)[1])
W2[0, 0] -= 2 * eps
down = loss_fn(forward(X, W1, b1, W2, b2)[1])
numeric = (up - down) / (2 * eps)
print(f"Gradient check: formula {analytic:.6f} vs numeric {numeric:.6f}")
