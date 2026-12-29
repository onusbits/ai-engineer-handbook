# Topic: 2.2.4 PyTorch
# Run: uv run stage-02/2.2.4-pytorch/torch_train.py
# Use case: train a small network to predict hotel booking cancellation
# No API, no key needed. Needs once: uv add torch   (big download, CPU is enough)

import torch
from torch import nn

torch.manual_seed(0)  # same random numbers every run

# 1. Tensors = numpy arrays that can also track gradients and run on a GPU
x = torch.tensor([2.0], requires_grad=True)
y = x**2 + 3 * x          # y = x^2 + 3x
y.backward()              # autograd: computes dy/dx for us
print("Autograd: dy/dx at x=2 is", x.grad.item(), "(formula 2x+3 = 7)")

# 2. Data: lead_days (scaled to 0..1) and prev_cancels (0..3) -> cancelled?
n = 800
lead = torch.rand(n)                           # 0..1 means 0..120 days
prev = torch.randint(0, 4, (n,)).float()
y_true = ((3.6 * lead + 0.9 * prev - 3 + 0.5 * torch.randn(n)) > 0).float().unsqueeze(1)
X = torch.stack([lead, prev / 3], dim=1)       # shape (800, 2), both columns 0..1

# 3. Model = a class (nn.Module). Layers in __init__, flow in forward.
class CancelNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(2, 8), nn.ReLU(),
            nn.Linear(8, 1),                   # no sigmoid here: the loss adds it safely
        )

    def forward(self, x):
        return self.layers(x)

model = CancelNet()
loss_fn = nn.BCEWithLogitsLoss()               # binary classification loss
optimizer = torch.optim.Adam(model.parameters(), lr=0.05)

# 4. The standard training loop: every PyTorch project has these 5 lines
for epoch in range(201):
    optimizer.zero_grad()                      # clear old gradients
    logits = model(X)                          # forward pass
    loss = loss_fn(logits, y_true)             # how wrong?
    loss.backward()                            # backprop
    optimizer.step()                           # update weights
    if epoch % 50 == 0:
        print(f"epoch {epoch:3d}  loss {loss.item():.3f}")

# 5. Evaluate with no gradient tracking (saves memory, faster)
model.eval()
with torch.no_grad():
    pred = (torch.sigmoid(model(X)) > 0.5).float()
    print("Train accuracy:", round((pred == y_true).float().mean().item(), 2))

torch.save(model.state_dict(), "cancel_net.pt")   # save only the weights
print("Saved weights: cancel_net.pt")
