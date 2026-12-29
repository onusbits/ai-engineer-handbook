# Topic: 2.4.1 Self-attention
# Run: uv run stage-02/2.4.1-self-attention/self_attention.py
# Use case: every word in a sentence looks at every other word (the core of a transformer)
# No API, no key needed. Needs: uv add numpy

import numpy as np

rng = np.random.default_rng(0)
words = ["guest", "booked", "a", "room"]
d_model = 8  # size of each word vector
d_k = 4      # size of query / key vectors

# Step 0: word vectors (a real model looks these up from an embedding table)
X = rng.normal(size=(len(words), d_model))  # shape (4 words, 8)

# Three learned weight matrices turn each word into a query, a key and a value
Wq = rng.normal(size=(d_model, d_k))
Wk = rng.normal(size=(d_model, d_k))
Wv = rng.normal(size=(d_model, d_k))


def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


Q, K, V = X @ Wq, X @ Wk, X @ Wv                # Query = "what I look for", Key = "what I offer", Value = "my content"
scores = Q @ K.T / np.sqrt(d_k)                 # every word scores every word: shape (4, 4)
weights = softmax(scores)                       # each ROW becomes weights that add up to 1
output = weights @ V                            # each word = weighted mix of all Values: shape (4, 4)

print("Attention weights (row = word looking, column = word looked at):")
print("          " + "  ".join(f"{w:>6s}" for w in words))
for w, row in zip(words, weights):
    print(f"{w:>8s}  " + "  ".join(f"{a:6.2f}" for a in row))
print("Each row sums to:", weights.sum(axis=1).round(2))
print("Output shape:", output.shape, "(same number of words, new context-aware vectors)")

# Why divide by sqrt(d_k)? Without it, big scores make softmax too sharp (one word gets ~1.0)
raw = softmax(Q @ K.T)
print("Max weight with scaling   :", round(float(weights.max()), 2))
print("Max weight without scaling:", round(float(raw.max()), 2))
