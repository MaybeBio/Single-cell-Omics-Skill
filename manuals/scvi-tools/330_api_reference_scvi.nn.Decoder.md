# scvi.nn.Decoder

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Decoder.html

# scvi.nn.Decoder

class scvi.nn.Decoder(*n_input*, *n_output*, *n_cat_list=None*, *n_layers=1*, *n_hidden=128*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L532-L605)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Decodes data from latent space to data space.

`n_input` dimensions to `n_output` dimensions using a fully-connected neural network of `n_hidden` layers. Output is the mean and variance of a multivariate Gaussian

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the input (latent space)

**n_output** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the output (data space)

**n_cat_list** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `None`)
A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
The number of fully-connected hidden layers

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
The number of nodes per hidden layer

**dropout_rate**
Dropout rate to apply to each of the hidden layers

**kwargs**
Keyword args for [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers")

## Attributes table

|                                                                    |     |
|--------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.Decoder.training "scvi.nn.Decoder.training") |     |

## Methods table

|                                                                                |                                              |
|--------------------------------------------------------------------------------|----------------------------------------------|
| [`forward`](#scvi.nn.Decoder.forward "scvi.nn.Decoder.forward")(x, \*cat_list) | The forward computation for a single sample. |

## Attributes

Decoder.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

Decoder.forward(*x*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L582-L605)
The forward computation for a single sample.

> 1.  Decodes the data from the latent space using the decoder network
>
> 2.  Returns tensors for the mean and variance of a multivariate distribution

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor with shape `(n_input,)`

**cat_list** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
list of category membership(s) for this sample

Returns:
2-tuple of [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") Mean and variance tensors of shape `(n_output,)`
