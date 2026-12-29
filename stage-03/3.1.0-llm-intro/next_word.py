# Topic: 3.1.0 LLM intro - an LLM only predicts the next word.
# Run: uv run stage-03/3.1.0-llm-intro/next_word.py
# Toy model: count which word follows which, then pick the most common one.
from collections import Counter, defaultdict

text = "book a room for friday . book a table for friday . book a room for monday ."
words = text.split()

# 1. "Training": count pairs (word -> next word)
nxt = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    nxt[a][b] += 1

# 2. "Generate": keep predicting the next word
out = ["book"]
for _ in range(5):
    out.append(nxt[out[-1]].most_common(1)[0][0])

print(" ".join(out))
print("after 'a' ->", dict(nxt["a"]))
