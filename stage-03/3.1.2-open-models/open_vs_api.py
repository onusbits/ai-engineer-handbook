# Topic: 3.1.2 Open models - when does self-hosting beat a paid API?
# Run: uv run stage-03/3.1.2-open-models/open_vs_api.py
# Numbers are examples. Put your real prices in.
API_PRICE_PER_1M_TOKENS = 0.50      # USD, blended input+output
GPU_SERVER_PER_MONTH = 600.0        # USD, one rented GPU box

def api_cost(tokens_per_month):
    return tokens_per_month / 1_000_000 * API_PRICE_PER_1M_TOKENS

for millions in (10, 100, 1000, 5000):
    tokens = millions * 1_000_000
    api = api_cost(tokens)
    cheaper = "self-host" if GPU_SERVER_PER_MONTH < api else "API"
    print(f"{millions:>5}M tokens/month | API ${api:>8.2f} | GPU ${GPU_SERVER_PER_MONTH:.2f} | {cheaper}")

# Break-even point
breakeven = GPU_SERVER_PER_MONTH / API_PRICE_PER_1M_TOKENS
print(f"Break-even: {breakeven:.0f}M tokens/month (ignores ops effort and quality gap)")
