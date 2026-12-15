r"""Python Zero-to-Practice | 10 Python libraries | Lesson 06: PyTorch

PyTorch is a machine-learning framework with tensor operations and automatic
differentiation. This example shows ten commonly used APIs and runs in Google
Colab.

Run:  python 10_06_pytorch.py

Expected output:
    tensor([[0., 0.],
            [0., 0.]])
    tensor([[0, 1, 2],
            [3, 4, 5]])
    tensor([[ 7., 10.],
            [15., 22.]])
    tensor(2.5000)
    torch.Size([4, 2])
    Training step finished
"""

import torch
import torch.nn as nn

x = torch.tensor([[1.0, 2.0], [3.0, 4.0]])     # 1. tensor(): make a tensor
print(torch.zeros(2, 2))                       # 2. zeros(): tensor of zeros
print(torch.arange(0, 6).reshape(2, 3))        # 3. arange(), 4. reshape()
print(x @ x)                                   # 5. matmul (@): matrix multiply
print(x.mean())                                # 6. mean(): average
print(torch.cat([x, x]).shape)                 # 7. cat(): join tensors
model = nn.Linear(2, 1)                        # 8. nn.Linear(): a layer
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)  # 9. SGD(): optimizer
loss = model(x).pow(2).mean()
loss.backward()                                # 10. backward(): gradients
optimizer.step()
print("Training step finished")
