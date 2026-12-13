# scvi.external.drvi.StackedLinearLayer

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.StackedLinearLayer.html

# scvi.external.drvi.StackedLinearLayer

class scvi.external.drvi.StackedLinearLayer(*n_stacks*, *in_features*, *out_features*, *bias=True*, *device=None*, *dtype=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_utils.py#L13-L244)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

A parallel stacked linear layer that applies multiple linear transformations in parallel.

This layer applies a linear transformation to multiple stacks/splits of the input. It’s particularly useful in additive decoders where different splits should be calculated in parallel.

Parameters:
**n_stacks** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of stacks/splits to process in parallel.

**in_features** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input features per stack.

**out_features** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of output features per stack.

**bias** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to include bias terms for each stack.

**device** [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") (default: `None`)
Device to place the layer on.

**dtype** [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)") (default: `None`)
Data type for the layer parameters.

Notes

The layer maintains separate weight and bias parameters for each stack: - Weight shape: (n_stacks, out_features, in_features) - Bias shape: (n_stacks, out_features) if bias=True, None otherwise

The forward pass applies the transformation to each stack independently: output\[b, s, o\] = sum_i(x\[b, s, i\] \* weight\[s, o, i\]) + bias\[s, o\]

This is equivalent to applying n_stacks separate linear layers in parallel, which is more efficient than using separate nn.Linear layers.

Examples

    >>> import torch
    >>> # Create a stacked linear layer with 4 stacks
    >>> layer = StackedLinearLayer(n_stacks=4, in_features=64, out_features=128)
    >>> # Input shape: (batch_size, n_stacks, in_features)
    >>> x = torch.randn(32, 4, 64)
    >>> # Forward pass
    >>> output = layer(x)
    >>> print(output.shape)  # torch.Size([32, 4, 128])
    >>> # Each stack has its own parameters
    >>> print(layer.weight.shape)  # torch.Size([4, 128, 64])
    >>> print(layer.bias.shape)  # torch.Size([4, 128])

## Attributes table

|                                                                                                                            |     |
|----------------------------------------------------------------------------------------------------------------------------|-----|
| [`n_stacks`](#scvi.external.drvi.StackedLinearLayer.n_stacks "scvi.external.drvi.StackedLinearLayer.n_stacks")             |     |
| [`in_features`](#scvi.external.drvi.StackedLinearLayer.in_features "scvi.external.drvi.StackedLinearLayer.in_features")    |     |
| [`out_features`](#scvi.external.drvi.StackedLinearLayer.out_features "scvi.external.drvi.StackedLinearLayer.out_features") |     |
| [`weight`](#scvi.external.drvi.StackedLinearLayer.weight "scvi.external.drvi.StackedLinearLayer.weight")                   |     |
| [`bias`](#scvi.external.drvi.StackedLinearLayer.bias "scvi.external.drvi.StackedLinearLayer.bias")                         |     |
| [`training`](#scvi.external.drvi.StackedLinearLayer.training "scvi.external.drvi.StackedLinearLayer.training")             |     |

## Methods table

|                                                                                                                                                 |                                                     |
|-------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`extra_repr`](#scvi.external.drvi.StackedLinearLayer.extra_repr "scvi.external.drvi.StackedLinearLayer.extra_repr")()                          | String representation for printing the layer.       |
| [`forward`](#scvi.external.drvi.StackedLinearLayer.forward "scvi.external.drvi.StackedLinearLayer.forward")(x\[, output_subset, stack_subset\]) | Forward pass through the stacked linear layer.      |
| [`reset_parameters`](#scvi.external.drvi.StackedLinearLayer.reset_parameters "scvi.external.drvi.StackedLinearLayer.reset_parameters")()        | Reset the layer parameters to their initial values. |

## Attributes

StackedLinearLayer.n_stacks: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")

<!-- -->

StackedLinearLayer.in_features: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")

<!-- -->

StackedLinearLayer.out_features: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")

<!-- -->

StackedLinearLayer.weight: [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

StackedLinearLayer.bias: [Tensor](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

StackedLinearLayer.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

StackedLinearLayer.extra_repr()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_utils.py#L239-L244)
String representation for printing the layer.

Return type:
[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

StackedLinearLayer.forward(*x*, *output_subset=None*, *stack_subset=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_utils.py#L142-L237)
Forward pass through the stacked linear layer.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Input tensor with shape (…, n_stacks, in_features). Any number of leading (batch) dimensions is supported; the transformation is only applied to the last two dimensions (stacks and features).

**output_subset** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Subset of outputs to provide in the output.

**stack_subset** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices for stacks in operation.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
torch.Tensor Output tensor with shape (…, n_stacks, out_features), matching the leading dimensions of the input.

Notes

The forward pass applies the linear transformation to each stack:

where: - …: arbitrary leading (batch) dimensions - s: stack index - i: input feature index - o: output feature index

The computation is performed efficiently using torch.bmm or broadcasting.

Examples

    >>> import torch
    >>> # Create layer
    >>> layer = StackedLinearLayer(n_stacks=3, in_features=10, out_features=5)
    >>> # Input: batch_size=2, n_stacks=3, in_features=10
    >>> x = torch.randn(2, 3, 10)
    >>> # Forward pass
    >>> output = layer(x)
    >>> print(output.shape)  # torch.Size([2, 3, 5])
    >>> # Extra leading dimensions are also supported
    >>> x = torch.randn(7, 2, 3, 10)
    >>> layer(x).shape  # torch.Size([7, 2, 3, 5])

<!-- -->

StackedLinearLayer.reset_parameters()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_utils.py#L92-L108)
Reset the layer parameters to their initial values.

This method reinitializes both weights and biases using the same initialization strategy as the default nn.Linear layer.

Notes

The initialization follows PyTorch’s default linear layer initialization: - Weights: Uniform distribution in \[-1/sqrt(in_features), 1/sqrt(in_features)\] - Biases: Uniform distribution in \[-1/sqrt(in_features), 1/sqrt(in_features)\]

This ensures that the variance of the output is approximately preserved across the layer.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
