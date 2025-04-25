import torch
import torchvision
from torchvision  import models
def load_model(path="efficientnet_b2.pth"):
    weights=torchvision.models.EfficientNet_B2_Weights.DEFAULT
    model=torchvision.models.efficientnet_b2(weights=weights)
    model.load_state_dict(torch.load(path))
    model.eval()
    return model


