# scvi.nn.DecoderTOTALVI

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderTOTALVI.html

# scvi.nn.DecoderTOTALVI

class scvi.nn.DecoderTOTALVI(*n_input*, *n_output_genes*, *n_output_proteins*, *n_cat_list=None*, *n_layers=1*, *n_hidden=256*, *dropout_rate=0*, *use_batch_norm=True*, *use_layer_norm=False*, *scale_activation='softmax'*, *activation_function_bg='softplus'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L752-L972)
Bases: [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Decodes data from a latent space of `n_input` dimensions `n_output` dimensions.

Uses a linear decoder.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the input (latent space)

**n_output_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the output (gene space)

**n_output_proteins** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
The dimensionality of the output (protein space)

**n_cat_list** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `None`)
A list containing the number of categories for each category of interest. Each category will be included using a one-hot encoding

**use_batch_norm** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `True`)
Whether to use batch norm in layers

**use_layer_norm** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `False`)
Whether to use layer norm in layers

**scale_activation** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'softmax'`, `'softplus'`\] (default: `'softmax'`)
Activation layer to use for px_scale_decoder

## Attributes table

|                                                                                  |     |
|----------------------------------------------------------------------------------|-----|
| [`training`](#scvi.nn.DecoderTOTALVI.training "scvi.nn.DecoderTOTALVI.training") |     |

## Methods table

|                                                                                                            |                                              |
|------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| [`forward`](#scvi.nn.DecoderTOTALVI.forward "scvi.nn.DecoderTOTALVI.forward")(z, library_gene, \*cat_list) | The forward computation for a single sample. |

## Attributes

DecoderTOTALVI.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

DecoderTOTALVI.forward(*z*, *library_gene*, *\*cat_list*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/nn/_base_components.py#L904-L972)
The forward computation for a single sample.

> 1.  Decodes the data from the latent space using the decoder network
>
> 2.  Returns local parameters for the ZINB distribution for genes
>
> 3.  Returns local parameters for the Mixture NB distribution for proteins
>
> We use the dictionary `px_` to contain the parameters of the ZINB/NB for genes. The rate refers to the mean of the NB, dropout refers to Bernoulli mixing parameters. `scale` refers to the quantity upon which differential expression is performed. For genes, this can be viewed as the mean of the underlying gamma distribution.
>
> We use the dictionary `py_` to contain the parameters of the Mixture NB distribution for proteins. `rate_fore` refers to foreground mean, while `rate_back` refers to background mean. `scale` refers to foreground mean adjusted for background probability and scaled to reside in simplex. `back_alpha` and `back_beta` are the posterior parameters for `rate_back`. `fore_scale` is the scaling factor that enforces `rate_fore` \> `rate_back`.

Parameters:
**z** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor with shape `(n_input,)`

**library_gene** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
library size

**cat_list** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
list of category membership(s) for this sample

Returns:
3-tuple (first 2-tuple [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)"), last [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")) parameters for the ZINB distribution of expression
