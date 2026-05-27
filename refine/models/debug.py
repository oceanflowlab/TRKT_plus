import torch
import torch.nn.functional as F
import torchvision
from torch import nn
from torchvision.models._utils import IntermediateLayerGetter
from typing import Dict, List

import timm
from timm.models import create_model as creat_transformer_backbone



s = timm.list_models()
# for item in s:
#     if str(s).startswith('TSCAM'):
#         print(s)
print(len(timm.list_models()))
import cait
print(len(timm.list_models()))