# Topic: 3.2.3 Quantization - store weights as small ints instead of floats.
# Run: uv run stage-03/3.2.3-quantization/quant_demo.py
weights = [0.50, -0.31, 0.02, 0.94, -0.87, 0.11]

# int8: map the biggest absolute value to 127
scale = max(abs(w) for w in weights) / 127
q = [round(w / scale) for w in weights]      # stored as int8
back = [v * scale for v in q]                # dequantized when used

print("scale :", round(scale, 5))
print("int8  :", q)
for w, b in zip(weights, back):
    print(f"  {w:+.3f} -> {b:+.3f}  (error {abs(w - b):.4f})")

params = 7_000_000_000
print(f"7B model: fp16 {params*2/1e9:.0f} GB | int8 {params/1e9:.0f} GB | int4 {params/2e9:.1f} GB")
