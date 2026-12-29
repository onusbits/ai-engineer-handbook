# Topic: 2.4.2 Multi-head attention
# Run: uv run stage-02/2.4.2-multihead/multi_head.py
# Use case: look at the same sentence in several "ways" at once (one head = one view)
# No API, no key needed. Needs: uv add numpy

import numpy as np

rng = np.random.default_rng(1)
words = ["guest", "booked", "a", "room"]
n_words, d_model, n_heads = len(words), 8, 2
d_head = d_model // n_heads  # each head works on a smaller slice: 8 / 2 = 4

X = rng.normal(size=(n_words, d_model))
Wq, Wk, Wv, Wo = (rng.normal(size=(d_model, d_model)) for _ in range(4))  # Wo mixes the heads


def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def split_heads(M):
    """(words, d_model) -> (heads, words, d_head)"""
    return M.reshape(n_words, n_heads, d_head).transpose(1, 0, 2)


Q, K, V = split_heads(X @ Wq), split_heads(X @ Wk), split_heads(X @ Wv)
scores = Q @ K.transpose(0, 2, 1) / np.sqrt(d_head)  # (heads, words, words)
weights = softmax(scores)                            # each head has its OWN attention map
per_head = weights @ V                               # (heads, words, d_head)
concat = per_head.transpose(1, 0, 2).reshape(n_words, d_model)  # glue heads side by side
output = concat @ Wo                                 # final mix, back to d_model

print("Shapes -> Q:", Q.shape, " weights:", weights.shape, " output:", output.shape)
for h in range(n_heads):
    print(f"\nHead {h} attention (row looks at column):")
    for w, row in zip(words, weights[h]):
        print(f"  {w:>7s}  " + "  ".join(f"{a:5.2f}" for a in row))

# Heads learn different things, so their maps are not the same
diff = np.abs(weights[0] - weights[1]).mean()
print(f"\nAverage difference between head 0 and head 1: {diff:.2f}")

# Parameter count stays the same as one big head: 4 matrices of d_model x d_model
print("Attention parameters:", 4 * d_model * d_model)
