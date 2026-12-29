# Topic: 2.2.3 Optimizers
# Run: uv run stage-02/2.2.3-optimizers/optim_compare.py
# Use case: compare how SGD, Momentum and Adam walk down the same loss "valley"
# No API, no key needed. Needs: uv add numpy

import numpy as np

# Loss valley: very steep in y, flat in x. Hard for plain SGD.
# SGD must use a tiny step (steep side limit), so it crawls along the flat side.  Minimum is at (0, 0).
def loss(p):
    x, y = p
    return 0.5 * (x**2 + 100 * y**2)


def grad(p):
    x, y = p
    return np.array([x, 100 * y])


def sgd(lr=0.019, steps=100):
    p = np.array([10.0, 2.0])
    for _ in range(steps):
        p = p - lr * grad(p)                  # step against the gradient
    return p


def momentum(lr=0.019, beta=0.9, steps=100):
    p, v = np.array([10.0, 2.0]), np.zeros(2)
    for _ in range(steps):
        v = beta * v + grad(p)                # keep a running "speed"
        p = p - lr * v
    return p


def adam(lr=0.5, b1=0.9, b2=0.999, eps=1e-8, steps=100):
    p = np.array([10.0, 2.0])
    m, v = np.zeros(2), np.zeros(2)
    for t in range(1, steps + 1):
        g = grad(p)
        m = b1 * m + (1 - b1) * g             # average of gradients (direction)
        v = b2 * v + (1 - b2) * g**2          # average of squared gradients (size)
        m_hat, v_hat = m / (1 - b1**t), v / (1 - b2**t)   # fix the early bias
        p = p - lr * m_hat / (np.sqrt(v_hat) + eps)       # each weight gets its own step
    return p


for name, fn in [("SGD", sgd), ("Momentum", momentum), ("Adam", adam)]:
    p = fn()
    print(f"{name:9s} after 100 steps: x={p[0]:8.4f} y={p[1]:8.4f} loss={loss(p):.5f}")

# Trap: learning rate too big => loss explodes instead of falling
p = sgd(lr=0.025, steps=100)
print(f"SGD with lr=0.025 (too big): loss={loss(p):.1e}  <- diverged")
