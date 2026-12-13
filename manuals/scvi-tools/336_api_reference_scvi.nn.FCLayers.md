# scvi.nn.FCLayers

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html

# scvi.nn.FCLayers

class scvi.nn.FCLayers(*n_in*, *n_out*, *n_cat_list=None*, *n_cont=0*, *n_layers=1*, *n_hidden=128*, *dropout_rate=0.1*, *use_batch_norm=True*, *use_layer_norm=False*, *use_activation=True*, *bias=True*, *inject_covariates=True*, *activation_fn=\<class 'torch.nn.modules.activation.ReLU'\>*, *residual=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L35-L246)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

A helper class to build fully-connected layers for a neural network.

Parameters:
**n_in** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the input

**n_out** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the output

**n_cat_list** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `None`)
A list containing, for each category of interest, the number of categories. Each category will be included using a one-hot encoding.

**n_cont** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
The dimensionality of the continuous covariates

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
The number of fully-connected hidden layers

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
The number of nodes per hidden layer

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate to apply to each of the hidden layers

**use_batch_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to have `BatchNorm` layers or not

**use_layer_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to have `LayerNorm` layers or not

**use_activation** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to have layer activation or not

**bias** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to learn bias in linear layers or not

**inject_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to inject covariates in each layer, or just the first (default).

**activation_fn** [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))") (default: `<class 'torch.nn.modules.activation.ReLU'>`)
Which activation function to use

**residual** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to add a residual skip connection around every block except the first, whenever that block’s input and output widths match. The first block is always excluded, so this requires `n_layers >= 2` to have any effect.

## Attributes table

|                                                                      |     |
|----------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.FCLayers.training "scvi.nn.FCLayers.training") |     |

## Methods table

|                                                                                                                                         |                                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| [`forward`](#scvi.nn.FCLayers.forward "scvi.nn.FCLayers.forward")(x, \*cat_list\[, cont\])                                              | Forward computation on `x`.                           |
| [`inject_into_layer`](#scvi.nn.FCLayers.inject_into_layer "scvi.nn.FCLayers.inject_into_layer")(layer_num)                              | Helper to determine if covariates should be injected. |
| [`set_online_update_hooks`](#scvi.nn.FCLayers.set_online_update_hooks "scvi.nn.FCLayers.set_online_update_hooks")(\[hook_first_layer\]) | Set online update hooks.                              |

## Attributes

FCLayers.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

FCLayers.forward(*x*, *\*cat_list*, *cont=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L172-L218)
Forward computation on `x`.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor of values with shape `(n_in,)`

**cat_list** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
list of category membership(s) for this sample

**cont** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
tensor of continuous covariates with shape `(n_cont,)`

**kwargs**
Extra per-call context threaded to the `_apply_layer` / `_apply_batch_norm` hooks for subclasses to consume; ignored by the base layers.

Returns:
[`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") tensor of shape `(n_out,)`

<!-- -->

FCLayers.inject_into_layer(*layer_num*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L121-L124)
Helper to determine if covariates should be injected.

Return type:
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

<!-- -->

FCLayers.set_online_update_hooks(*hook_first_layer=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L145-L170)
Set online update hooks.
