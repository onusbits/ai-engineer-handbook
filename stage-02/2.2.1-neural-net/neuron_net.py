# Topic: 2.2.1 Neural networks
# Run: uv run stage-02/2.2.1-neural-net/neuron_net.py
# Use case: see why ONE neuron is not enough, and how a hidden layer fixes it
# No API, no key needed. Needs: uv add numpy

import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))  # squashes any number into 0..1


def neuron(x, w, b):
    """One neuron = weighted sum + bias, then activation."""
    return sigmoid(x @ w + b)


# Hotel rule (XOR): offer a discount if the guest is NEW or has a COUPON, but not both.
# Inputs: [is_new, has_coupon]
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
target = np.array([0, 1, 1, 0])

# Weights set by hand, so we can read them. (Training finds them automatically: next lesson.)
# Hidden neuron 1 acts like OR, hidden neuron 2 acts like AND.
W1 = np.array([[20.0, 20.0],
               [20.0, 20.0]])
b1 = np.array([-10.0, -30.0])
# Output neuron: OR but NOT AND
W2 = np.array([20.0, -20.0])
b2 = -10.0

hidden = neuron(X, W1, b1)        # layer 1: shape (4, 2)
output = neuron(hidden, W2, b2)   # layer 2: shape (4,)

print("is_new coupon -> offer discount?")
for row, out, t in zip(X, output, target):
    print(f"   {row}  -> {out:.2f}  (expected {t})")

params = W1.size + b1.size + W2.size + 1
print("Total parameters (weights + biases):", params)
print("Predictions match target:", bool(np.array_equal(output.round(), target)))
