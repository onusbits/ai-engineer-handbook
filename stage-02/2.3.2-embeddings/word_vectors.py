# Topic: 2.3.2 Embeddings
# Run: uv run stage-02/2.3.2-embeddings/word_vectors.py
# Use case: turn words and sentences into vectors so "similar meaning" = "close numbers"
# No API, no key needed. Needs: uv add numpy scikit-learn

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

# Tiny corpus: words used in similar contexts will get similar vectors
sentences = [
    "the room was clean and the bed was soft",
    "the suite was clean and the sofa was soft",
    "the room was dirty and the bed was hard",
    "breakfast was tasty and the buffet was fresh",
    "dinner was tasty and the menu was fresh",
    "the staff was friendly and the manager was helpful",
    "the receptionist was friendly and the staff was polite",
]
tokens = [s.split() for s in sentences]
vocab = sorted({w for s in tokens for w in s})
idx = {w: i for i, w in enumerate(vocab)}

# Step 1: co-occurrence counts. Which words appear near each other (window = 2)?
co = np.zeros((len(vocab), len(vocab)))
for s in tokens:
    for i, w in enumerate(s):
        for j in range(max(0, i - 2), min(len(s), i + 3)):
            if i != j:
                co[idx[w], idx[s[j]]] += 1

# Step 2: the embedding of a word = its row of counts (who it appears with).
# Real models learn short dense vectors (hundreds of numbers); the idea is the same.
emb = co
STOP = {"the", "and", "was"}  # skip filler words when showing neighbours


def cosine(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


def similar(word, top=3):
    scores = {w: cosine(emb[idx[word]], emb[idx[w]]) for w in vocab if w != word and w not in STOP}
    return sorted(scores.items(), key=lambda kv: -kv[1])[:top]


print("Vector for 'room' (first 8 numbers):", emb[idx["room"]][:8])
for w in ("room", "bed", "clean"):
    print(f"Closest to {w!r:11}:", [(k, round(v, 2)) for k, v in similar(w)])

# Sentence similarity with TF-IDF vectors (the old way; real apps use model embeddings)
queries = ["clean room with soft bed", "rude staff", "tasty breakfast buffet"]
vec = TfidfVectorizer().fit(sentences + queries)
S_vec, Q_vec = vec.transform(sentences), vec.transform(queries)
sim = (Q_vec @ S_vec.T).toarray()
print()
for q, row in zip(queries, sim):
    best = int(row.argmax())
    print(f"{q!r:30} -> best match: {sentences[best]!r} ({row[best]:.2f})")
