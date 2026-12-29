# Topic: 2.4.7 Inference
# Run: uv run stage-02/2.4.7-inference/decode_sampling.py
# Use case: how an LLM picks the next token (temperature, top-k, top-p) and why KV cache saves work
# No API, no key needed. Needs: uv add numpy

import numpy as np

rng = np.random.default_rng(4)
tokens = ["booking", "room", "cancel", "pizza", "refund", "stay"]
logits = np.array([3.0, 2.5, 2.0, -1.0, 1.0, 0.5])  # raw model scores for the next token


def softmax(x):
    e = np.exp(x - x.max())
    return e / e.sum()


def show(name, p):
    print(f"{name:22s}", " ".join(f"{t}={v:.2f}" for t, v in zip(tokens, p)))


# Temperature: low = confident and boring, high = random and creative
for temp in (0.2, 1.0, 2.0):
    show(f"temperature {temp}", softmax(logits / temp))


def top_k(p, k):
    keep = np.argsort(-p)[:k]
    q = np.zeros_like(p)
    q[keep] = p[keep]
    return q / q.sum()


def top_p(p, threshold):
    order = np.argsort(-p)
    cum = np.cumsum(p[order])
    keep = order[: int(np.searchsorted(cum, threshold)) + 1]  # smallest set with prob >= threshold
    q = np.zeros_like(p)
    q[keep] = p[keep]
    return q / q.sum()


p = softmax(logits)
show("top-k (k=3)", top_k(p, 3))
show("top-p (p=0.9)", top_p(p, 0.9))

print("\nGreedy pick :", tokens[int(np.argmax(p))])
picks = [tokens[rng.choice(len(tokens), p=top_p(softmax(logits / 1.0), 0.9))] for _ in range(8)]
print("Sampled x8  :", picks)


# KV cache: generating token N needs keys/values of tokens 1..N-1. Cache them, do not recompute.
def attention_work(prompt_len: int, new_tokens: int, use_cache: bool) -> int:
    work = 0
    for step in range(new_tokens):
        length = prompt_len + step + 1
        work += length if use_cache else length * (length + 1) // 2  # without cache: redo every earlier token
    return work


no_cache = attention_work(500, 200, False)
cache = attention_work(500, 200, True)
print(f"\nWork units, 500-token prompt + 200 new tokens: no cache = {no_cache:,}, KV cache = {cache:,} ({no_cache / cache:.0f}x less)")

# KV cache memory is the price: 2 (K and V) x layers x heads x head_dim x tokens x bytes
layers, heads, head_dim, ctx, nbytes = 32, 32, 128, 8000, 2
gb = 2 * layers * heads * head_dim * ctx * nbytes / 1024**3
print(f"KV cache for one 8000-token chat on a 7B-size model (float16): about {gb:.1f} GB")
