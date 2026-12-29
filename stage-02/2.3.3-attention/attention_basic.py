# Topic: 2.3.3 Attention
# Run: uv run stage-02/2.3.3-attention/attention_basic.py
# Use case: a model decides WHICH words matter when it reads one word of a review
# No API, no key needed. Needs: uv add numpy

import numpy as np

words = ["the", "room", "was", "clean", "but", "staff", "were", "rude"]

# Each word has a hand-made 3-number "meaning": [thing, quality, negative-ness]
# (A real model learns these numbers. Here we set them so we can read the result.)
vectors = {
    "the": [0.1, 0.0, 0.0], "room": [1.0, 0.1, 0.0], "was": [0.0, 0.2, 0.0],
    "clean": [0.1, 1.0, 0.0], "but": [0.0, 0.1, 0.3], "staff": [1.0, 0.0, 0.1],
    "were": [0.0, 0.2, 0.0], "rude": [0.1, 0.9, 1.0],
}
V = np.array([vectors[w] for w in words])


def softmax(x):
    e = np.exp(x - x.max())  # subtract max so exp never overflows
    return e / e.sum()


# Query = what the word "rude" is looking for: a THING it describes
query = np.array([1.0, 0.2, 0.0])

scores = V @ query          # step 1: how well does each word match the query?
weights = softmax(scores * 3)  # step 2: turn scores into weights that add up to 1
context = weights @ V       # step 3: weighted mix of all words = the new meaning

print("word    weight")
for w, a in zip(words, weights):
    print(f"{w:7s} {a:.2f} {'#' * int(a * 40)}")
print("sum of weights:", round(float(weights.sum()), 2))
print("context vector:", context.round(2))
