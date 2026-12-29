# Topic: 2.2.5 GPU basics
# Run: uv run stage-02/2.2.5-gpu/gpu_check.py
# Use case: know if a GPU is available, and how much memory a model needs
# No API, no key needed. Needs once: uv add torch   (works on CPU-only laptops too)

import time

import torch


def pick_device() -> torch.device:
    """Standard device choice: NVIDIA GPU, then Apple GPU, then CPU."""
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def model_memory_gb(params_billion: float, bytes_per_param: float) -> float:
    """Memory to just HOLD the weights. Training needs about 3-4x more."""
    return params_billion * 1e9 * bytes_per_param / 1024**3


def time_matmul(device: torch.device, size: int = 2000) -> float:
    a = torch.randn(size, size, device=device)
    b = torch.randn(size, size, device=device)
    a @ b                                       # warm-up run (first call is slow)
    if device.type == "cuda":
        torch.cuda.synchronize()                # GPU runs async: wait before timing
    start = time.perf_counter()
    for _ in range(10):
        a @ b
    if device.type == "cuda":
        torch.cuda.synchronize()
    return (time.perf_counter() - start) / 10


device = pick_device()
print("Device in use:", device)
if device.type == "cuda":
    print("GPU name     :", torch.cuda.get_device_name(0))
    free, total = torch.cuda.mem_get_info()
    print(f"GPU memory   : {free / 1024**3:.1f} GB free of {total / 1024**3:.1f} GB")

cpu_t = time_matmul(torch.device("cpu"))
print(f"2000x2000 matrix multiply on CPU   : {cpu_t * 1000:.1f} ms")
if device.type != "cpu":
    gpu_t = time_matmul(device)
    print(f"2000x2000 matrix multiply on {device.type:4s}: {gpu_t * 1000:.1f} ms  ({cpu_t / gpu_t:.0f}x faster)")

# Why quantization matters: same 7B model, different precision
for name, nbytes in [("float32", 4), ("float16", 2), ("int8", 1), ("int4", 0.5)]:
    print(f"7B model in {name:8s}: {model_memory_gb(7, nbytes):5.1f} GB")

# Moving data between CPU and GPU is slow: keep tensors on ONE device.
x = torch.ones(3).to(device)       # model and data must be on the same device
print("Tensor lives on:", x.device)
