# Topic: 2.4.6 Fine-tuning
# Run: uv run stage-02/2.4.6-finetuning/domain_tune.py
# Use case: general model -> hotel-specific model with a little extra training (+ LoRA size maths)
# No API, no key needed. Needs: uv add numpy

import numpy as np

general = """
the man read a book . the man ate lunch . the woman read a letter . the woman drove a car .
the child played a game . the child ate lunch . the man drove a car . the woman ate lunch .
the dog chased a ball . the man read a letter . the child read a book . the woman played a game .
""".split()

hotel = """
the guest booked a room . the guest cancelled a booking . the guest asked for a late checkout .
the staff upgraded a room . the guest booked a suite . the staff confirmed a booking .
the guest asked for a late checkout . the staff upgraded a suite .
""".split()

hotel_test = "the guest booked a suite . the staff confirmed a booking .".split()

vocab = sorted(set(general) | set(hotel) | set(hotel_test))
idx = {w: i for i, w in enumerate(vocab)}
V = len(vocab)


def count_matrix(words: list) -> np.ndarray:
    c = np.zeros((V, V))
    for a, b in zip(words, words[1:]):
        c[idx[a], idx[b]] += 1
    return c


def perplexity(counts: np.ndarray, words: list) -> float:
    probs = (counts + 0.1) / (counts + 0.1).sum(axis=1, keepdims=True)  # smoothing
    logp = [np.log(probs[idx[a], idx[b]]) for a, b in zip(words, words[1:])]
    return float(np.exp(-np.mean(logp)))


pre = count_matrix(general)                  # step 1: PRETRAIN on general text
print("Pretrained model on hotel test text  : perplexity", round(perplexity(pre, hotel_test), 2))

# Step 2: FINE-TUNE = keep what was learned, add (weighted) domain examples on top
tuned = pre + 3.0 * count_matrix(hotel)
print("Fine-tuned model on hotel test text  : perplexity", round(perplexity(tuned, hotel_test), 2), "(lower = better)")

# Trap: too much tuning can erase general skill ("catastrophic forgetting")
general_test = "the man read a book . the child ate lunch .".split()
print("General test BEFORE tuning           : perplexity", round(perplexity(pre, general_test), 2))
print("General test AFTER tuning            : perplexity", round(perplexity(tuned, general_test), 2))
overtuned = pre * 0.1 + 30.0 * count_matrix(hotel)
print("General test after OVER-tuning       : perplexity", round(perplexity(overtuned, general_test), 2))

# LoRA maths: train two small matrices instead of the big one
d, rank = 4096, 8
full = d * d
lora = 2 * d * rank
print(f"\nOne {d}x{d} layer: full fine-tune = {full:,} params, LoRA (rank {rank}) = {lora:,} params")
print(f"LoRA trains only {lora / full:.2%} of that layer")
