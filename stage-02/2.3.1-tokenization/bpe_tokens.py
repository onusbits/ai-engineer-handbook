# Topic: 2.3.1 Tokenization
# Run: uv run stage-02/2.3.1-tokenization/bpe_tokens.py
# Use case: see how an LLM splits hotel text into tokens (BPE from scratch) and what it costs
# No API, no key needed. Pure Python, no package to install.

from collections import Counter

corpus = "booking booked booking bookings room rooms roommate checkin checkin checkout checkout"


def get_pairs(words: dict) -> Counter:
    """Count how often each neighbouring pair of symbols appears."""
    pairs = Counter()
    for symbols, freq in words.items():
        for a, b in zip(symbols, symbols[1:]):
            pairs[(a, b)] += freq
    return pairs


def merge_pair(words: dict, pair: tuple) -> dict:
    """Replace every occurrence of the pair with one joined symbol."""
    merged = {}
    for symbols, freq in words.items():
        out, i = [], 0
        while i < len(symbols):
            if i < len(symbols) - 1 and (symbols[i], symbols[i + 1]) == pair:
                out.append(symbols[i] + symbols[i + 1])  # join the two symbols
                i += 2
            else:
                out.append(symbols[i])
                i += 1
        merged[tuple(out)] = freq
    return merged


def train_bpe(text: str, num_merges: int) -> list:
    # Start: every word is a tuple of single characters
    words = {tuple(w): c for w, c in Counter(text.split()).items()}
    merges = []
    for _ in range(num_merges):
        pairs = get_pairs(words)
        if not pairs:
            break
        best = pairs.most_common(1)[0][0]  # the most frequent pair becomes a new token
        words = merge_pair(words, best)
        merges.append(best)
    return merges


def tokenize(word: str, merges: list) -> list:
    symbols = tuple(word)
    for pair in merges:  # apply the learned merges in the same order
        symbols = tuple(merge_pair({symbols: 1}, pair).popitem()[0])
    return list(symbols)


merges = train_bpe(corpus, num_merges=30)
print("First 6 merges:", [a + b for a, b in merges[:6]])

for word in ["booking", "bookings", "checkout", "roommates", "rebooking"]:
    print(f"{word:10s} -> {tokenize(word, merges)}")  # unseen words still work

# Why it matters: cost and context are counted in TOKENS, not words
sentence = "Please confirm my booking for two rooms"
print("\nWords :", len(sentence.split()))
print("Chars :", len(sentence))
print("BPE   :", len([t for w in sentence.lower().split() for t in tokenize(w, merges)]), "(our tiny BPE)")
tokens = 1_000_000
print(f"Example price: {tokens:,} tokens x Rs 20 per 1M tokens = Rs {tokens / 1_000_000 * 20:.0f}")
