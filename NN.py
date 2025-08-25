##Import Libraries
import torch
import torch.nn as nn

##Create input_tensor with 3 features
input_tensor = torch.tensor([[0.3471, 0.4547, -0.2356]])

##Define linear layer
linear_layer = nn.Linear(
input_tensor=3,
out_features=2
)
##pass input through linear layer
output = linear_layer(input_tensor)
print (output)
