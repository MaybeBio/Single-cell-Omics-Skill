# scvi.external.methylvi.DecoderMETHYLVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.DecoderMETHYLVI.html

# scvi.external.methylvi.DecoderMETHYLVI

class scvi.external.methylvi.DecoderMETHYLVI(*n_input*, *n_output*, *n_cat_list=None*, *n_layers=1*, *n_hidden=128*, *inject_covariates=True*, *use_batch_norm=False*, *use_layer_norm=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_base_components.py#L451-L555)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Decodes data from latent space of `n_input` dimensions into `n_output` dimensions.

Uses a fully-connected neural network of `n_hidden` layers.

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

**inject_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to inject covariates in each layer, or just the first (default).

**use_batch_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use batch norm in layers

**use_layer_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to use layer norm in layers

**scale_activation**
Activation layer to use for px_scale_decoder

**\*\*kwargs**
Keyword args for [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers").

## Attributes table

|                                                                                                                  |     |
|------------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.methylvi.DecoderMETHYLVI.training "scvi.external.methylvi.DecoderMETHYLVI.training") |     |

## Methods table

|                                                                                                                                          |                                              |
|------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| [`forward`](#scvi.external.methylvi.DecoderMETHYLVI.forward "scvi.external.methylvi.DecoderMETHYLVI.forward")(dispersion, z, \*cat_list) | The forward computation for a single sample. |

## Attributes

DecoderMETHYLVI.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

DecoderMETHYLVI.forward(*dispersion*, *z*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_base_components.py#L519-L555)
The forward computation for a single sample.

> 1.  Decodes the data from the latent space using the decoder network
>
> 2.  Returns parameters for the beta-binomial distribution of methylation
>
> 3.  If `dispersion != 'region-cell'` then value for that param will be `None`

Parameters:
**dispersion** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
One of the following

- `'region'` - dispersion parameter of NB is constant per region across cells

- `'region-cell'` - dispersion can differ for every region in every cell

**z** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor with shape `(n_input,)`

**library_size**
library size

**cat_list** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
list of category membership(s) for this sample

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

Returns:
2-tuple of [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") parameters for the Beta distribution of mean methylation values
