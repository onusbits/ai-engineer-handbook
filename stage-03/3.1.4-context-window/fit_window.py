# Topic: 3.1.4 Context window - keep chat history inside a token budget.
# Run: uv run stage-03/3.1.4-context-window/fit_window.py
def est_tokens(text):
    # Rough rule: 1 token ~ 4 characters. Real count comes from the API.
    return max(1, len(text) // 4)

def fit_history(system, history, user_msg, budget=60, reserve_for_answer=20):
    """Drop the oldest turns until everything fits."""
    fixed = est_tokens(system) + est_tokens(user_msg) + reserve_for_answer
    kept, used = [], fixed
    for turn in reversed(history):          # newest first
        cost = est_tokens(turn["content"])
        if used + cost > budget:
            break
        kept.append(turn)
        used += cost
    return list(reversed(kept)), used

history = [{"role": "user" if i % 2 == 0 else "assistant",
            "content": f"turn {i}: " + "word " * 12} for i in range(10)]
kept, used = fit_history("You are a booking bot.", history, "Book Friday please", budget=70)
print(f"kept {len(kept)} of {len(history)} turns, about {used} tokens")
print("oldest kept:", kept[0]["content"][:20])
