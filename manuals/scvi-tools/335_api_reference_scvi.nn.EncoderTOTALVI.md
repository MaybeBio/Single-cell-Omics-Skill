# scvi.nn.EncoderTOTALVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.EncoderTOTALVI.html

# scvi.nn.EncoderTOTALVI

class scvi.nn.EncoderTOTALVI(*n_input*, *n_output*, *n_cat_list=None*, *n_layers=2*, *n_hidden=256*, *dropout_rate=0.1*, *distribution='ln'*, *use_batch_norm=True*, *use_layer_norm=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L976-L1112)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Encodes data of `n_input` dimensions into a latent space of `n_output` dimensions.

Uses a fully-connected neural network of `n_hidden` layers.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the input (data space)

**n_output** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the output (latent space)

**n_cat_list** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `None`)
A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
The number of fully-connected hidden layers

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
The number of nodes per hidden layer

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate to apply to each of the hidden layers

**distribution** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'ln'`)
Distribution of the latent space, one of

- `'normal'` - Normal distribution

- `'ln'` - Logistic normal

**use_batch_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use batch norm in layers

**use_layer_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use layer norm

## Attributes table

|                                                                                  |     |
|----------------------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.EncoderTOTALVI.training "scvi.nn.EncoderTOTALVI.training") |     |

## Methods table

|                                                                                                                                                          |                                                                |
|----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| [`forward`](#scvi.nn.EncoderTOTALVI.forward "scvi.nn.EncoderTOTALVI.forward")(data, \*cat_list)                                                          | The forward computation for a single sample.                   |
| [`reparameterize_transformation`](#scvi.nn.EncoderTOTALVI.reparameterize_transformation "scvi.nn.EncoderTOTALVI.reparameterize_transformation")(mu, var) | Reparameterization trick to sample from a normal distribution. |

## Attributes

EncoderTOTALVI.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

EncoderTOTALVI.forward(*data*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L1063-L1112)
The forward computation for a single sample.

> 1.  Encodes the data into latent space using the encoder network
>
> 2.  Generates a mean \\ q_m \\ and variance \\ q_v \\
>
> 3.  Samples a new value from an i.i.d. latent distribution

The dictionary `latent` contains the samples of the latent variables, while `untran_latent` contains the untransformed versions of these latent variables. For example, the library size is log normally distributed, so `untran_latent["l"]` gives the normal sample that was later exponentiated to become `latent["l"]`. The logistic normal distribution is equivalent to applying softmax to a normal sample.

Parameters:
**data** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor with shape `(n_input,)`

**cat_list** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
list of category membership(s) for this sample

Returns:
6-tuple. First 4 of [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), next 2 are `dict` of [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") tensors of shape `(n_latent,)` for mean and var, and sample

<!-- -->

EncoderTOTALVI.reparameterize_transformation(*mu*, *var*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L1057-L1061)
Reparameterization trick to sample from a normal distribution.
