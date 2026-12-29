# Topic: 2.4.4 Encoder / Decoder
# Run: uv run stage-02/2.4.4-encoder-decoder/enc_dec_masks.py
# Use case: see the key difference: encoder looks both ways, decoder looks only backwards
# No API, no key needed. Needs: uv add numpy

import numpy as np

rng = np.random.default_rng(3)
d = 6


def softmax(x):
    e = np.exp(x - x.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def attention(Q, K, V, mask=None):
    scores = Q @ K.T / np.sqrt(d)
    if mask is not None:
        scores = np.where(mask, scores, -1e9)  # blocked positions get a huge negative score => weight 0
    w = softmax(scores)
    return w @ V, w


def show(title, w, rows, cols):
    print(title)
    print("          " + " ".join(f"{c:>8s}" for c in cols))
    for r, row in zip(rows, w):
        print(f"{r:>8s}  " + " ".join(f"{a:8.2f}" for a in row))
    print()


src = ["room", "for", "two", "nights"]   # input sentence (encoder side)
tgt = ["<start>", "book", "now"]         # output so far (decoder side)
S = rng.normal(size=(len(src), d))
T = rng.normal(size=(len(tgt), d))

# 1. ENCODER self-attention: no mask. Every word sees every word (past AND future).
_, w_enc = attention(S, S, S)
show("Encoder (full view):", w_enc, src, src)

# 2. DECODER self-attention: causal mask. A word sees only itself and earlier words.
causal = np.tril(np.ones((len(tgt), len(tgt)), dtype=bool))  # lower triangle = allowed
_, w_dec = attention(T, T, T, mask=causal)
show("Decoder (causal mask, cannot see the future):", w_dec, tgt, tgt)

# 3. CROSS-attention: decoder asks questions (Q), encoder answers (K, V)
_, w_cross = attention(T, S, S)
show("Cross-attention (decoder looks at the input):", w_cross, tgt, src)

print("Future leak in decoder?", bool((w_dec[np.triu_indices(len(tgt), k=1)] > 1e-6).any()))
print("Model families -> encoder-only: BERT | decoder-only: GPT, Gemini, Claude | encoder-decoder: T5")
