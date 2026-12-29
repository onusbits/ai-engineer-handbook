# Topic: 2.4.3 Positional encoding
# Run: uv run stage-02/2.4.3-positional/pos_encoding.py
# Use case: attention does not know word ORDER, so we add position numbers
# No API, no key needed. Needs: uv add numpy

import numpy as np

rng = np.random.default_rng(2)
d_model = 8
vocab = {"guest": 0, "cancelled": 1, "hotel": 2}
E = rng.normal(size=(len(vocab), d_model))  # embedding table


def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


Wq, Wk, Wv = (rng.normal(size=(d_model, d_model)) for _ in range(3))


def self_attention(X):
    Q, K, V = X @ Wq, X @ Wk, X @ Wv
    return softmax(Q @ K.T / np.sqrt(d_model)) @ V


def sinusoidal(n_positions: int, d: int) -> np.ndarray:
    """Original transformer positions: sin and cos waves of different speeds."""
    pos = np.arange(n_positions)[:, None]           # 0, 1, 2, ...
    i = np.arange(d // 2)[None, :]                  # frequency index
    angle = pos / (10000 ** (2 * i / d))
    pe = np.zeros((n_positions, d))
    pe[:, 0::2] = np.sin(angle)                     # even columns: sin
    pe[:, 1::2] = np.cos(angle)                     # odd columns: cos
    return pe


a = ["guest", "cancelled", "hotel"]   # "guest cancelled hotel"
b = ["hotel", "cancelled", "guest"]   # same words, different order = different meaning
Xa = E[[vocab[w] for w in a]]
Xb = E[[vocab[w] for w in b]]

# WITHOUT positions: "guest" gets the same output vector in both sentences
out_a, out_b = self_attention(Xa), self_attention(Xb)
same = np.allclose(out_a[0], out_b[2])
print("No positions  -> 'guest' vector same in both orders?", same, "(model cannot see order)")

# WITH positions
pe = sinusoidal(3, d_model)
out_a2, out_b2 = self_attention(Xa + pe), self_attention(Xb + pe)
same2 = np.allclose(out_a2[0], out_b2[2])
print("With positions-> 'guest' vector same in both orders?", same2, "(order now matters)")

print("\nPosition vectors (first 4 numbers):")
for p in range(3):
    print(f"  position {p}:", pe[p][:4].round(2))
