# scvi.nn.Encoder

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html

# scvi.nn.Encoder

class scvi.nn.Encoder(*n_input*, *n_output*, *n_cat_list=None*, *n_layers=1*, *n_hidden=128*, *dropout_rate=0.1*, *distribution='normal'*, *var_eps=0.0001*, *var_activation=None*, *return_dist=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L250-L351)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Encode data of `n_input` dimensions into a latent space of `n_output` dimensions.

Uses a fully-connected neural network of `n_hidden` layers.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the input (data space)

**n_output** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the output (latent space)

**n_cat_list** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `None`)
A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
The number of fully-connected hidden layers

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
The number of nodes per hidden layer

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate to apply to each of the hidden layers

**distribution** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'normal'`)
Distribution of z

**var_eps** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0001`)
Minimum value for the variance; used for numerical stability

**var_activation** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Callable used to ensure positivity of the variance. Defaults to [`torch.exp()`](https://docs.pytorch.org/docs/master/generated/torch.exp.html#torch.exp "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**return_dist** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Directly return the distribution of z instead of its parameters.

**\*\*kwargs**
Keyword args for [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers")

## Attributes table

|                                                                    |     |
|--------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.Encoder.training "scvi.nn.Encoder.training") |     |

## Methods table

|                                                                                |                                              |
|--------------------------------------------------------------------------------|----------------------------------------------|
| [`forward`](#scvi.nn.Encoder.forward "scvi.nn.Encoder.forward")(x, \*cat_list) | The forward computation for a single sample. |

## Attributes

Encoder.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

Encoder.forward(*x*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L322-L351)
The forward computation for a single sample.

> 1.  Encodes the data into latent space using the encoder network
>
> 2.  Generates a mean \\ q_m \\ and variance \\ q_v \\
>
> 3.  Samples a new value from i.i.d. multivariate normal \\ \sim Ne(q_m, \mathbf{I}q_v) \\

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor with shape (n_input,)

**cat_list** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
list of category membership(s) for this sample

Returns:
3-tuple of [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") tensors of shape `(n_latent,)` for mean and var, and sample
