# Topic: 3.2.5 LoRA / PEFT - train two small matrices instead of one huge one.
# Run: uv run stage-03/3.2.5-lora/lora_math.py
d, r = 4096, 8                       # layer size, LoRA rank

full = d * d                         # full fine-tune: every weight changes
lora = d * r + r * d                 # A (d x r) + B (r x d)
print(f"full layer : {full:,} params")
print(f"LoRA r={r}   : {lora:,} params ({lora / full:.2%} of full)")

# Tiny real example: W stays frozen, only A and B learn.
def matmul(x, y):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*y)] for row in x]

W = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]      # frozen 3x3
A = [[1], [0], [2]]                         # 3x1  (rank 1)
B = [[0.1, 0.0, 0.2]]                       # 1x3
delta = matmul(A, B)                        # change = A x B
new_W = [[W[i][j] + delta[i][j] for j in range(3)] for i in range(3)]
print("W + A@B =", new_W)
