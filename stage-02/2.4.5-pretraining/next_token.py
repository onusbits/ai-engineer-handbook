# Topic: 2.4.5 Pretraining
# Run: uv run stage-02/2.4.5-pretraining/next_token.py
# Use case: "pretraining" in miniature: learn to predict the next word from lots of text
# No API, no key needed. Needs: uv add numpy

import numpy as np

# Our "internet": a small pile of general text (no labels, no questions, just text)
text = """
the guest booked a room . the guest booked a table . the guest paid the bill .
the staff cleaned the room . the staff served the dinner . the staff greeted the guest .
a room has a bed . a room has a window . a table has four chairs .
the guest ate dinner . the guest left the hotel . the hotel has a pool .
""".split()

vocab = sorted(set(text))
idx = {w: i for i, w in enumerate(vocab)}
V = len(vocab)

# Training = count which word follows which word (a "bigram" language model).
# A real LLM does the same task (predict the next token) with a giant transformer.
counts = np.ones((V, V)) * 0.1  # small smoothing so nothing is exactly zero
for a, b in zip(text, text[1:]):
    counts[idx[a], idx[b]] += 1
probs = counts / counts.sum(axis=1, keepdims=True)  # each row = next-word probabilities


def next_words(word, top=3):
    row = probs[idx[word]]
    return [(vocab[i], round(float(row[i]), 2)) for i in np.argsort(-row)[:top]]


def perplexity(sentence: str) -> float:
    """How surprised is the model? Lower = better (1.0 = never surprised)."""
    w = sentence.split()
    logp = [np.log(probs[idx[a], idx[b]]) for a, b in zip(w, w[1:])]
    return float(np.exp(-np.mean(logp)))


print("After 'guest':", next_words("guest"))
print("After 'room'  :", next_words("room"))
print("Perplexity 'the guest booked a room'  :", round(perplexity("the guest booked a room"), 2))
print("Perplexity 'room a booked guest the'  :", round(perplexity("room a booked guest the"), 2), "(scrambled = more surprise)")

# Generate: start with a word and keep sampling the next one
rng = np.random.default_rng(5)
word, out = "the", ["the"]
for _ in range(8):
    word = vocab[rng.choice(V, p=probs[idx[word]])]
    out.append(word)
print("Generated:", " ".join(out))
print("Vocabulary size:", V, "| training words:", len(text))
