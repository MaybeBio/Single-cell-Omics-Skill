# scvi.external.gimvi.JVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.gimvi.JVAE.html

# scvi.external.gimvi.JVAE

class scvi.external.gimvi.JVAE(*dim_input_list*, *total_genes*, *indices_mappings*, *gene_likelihoods*, *model_library_bools*, *library_log_means*, *library_log_vars*, *n_latent=10*, *n_layers_encoder_individual=1*, *n_layers_encoder_shared=1*, *dim_hidden_encoder=64*, *n_layers_decoder_individual=0*, *n_layers_decoder_shared=0*, *dim_hidden_decoder_individual=64*, *dim_hidden_decoder_shared=64*, *dropout_rate_encoder=0.2*, *dropout_rate_decoder=0.2*, *n_batch=0*, *n_labels=0*, *dispersion='gene-batch'*, *log_variational=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L18-L529)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Joint variational auto-encoder for imputing missing genes in spatial data.

Implementation of gimVI \[[Lopez *et al.*, 2019](https://docs.scvi-tools.org/en/stable/references.html#id25 "Romain Lopez, Achille Nazaret, Maxime Langevin, Jules Samaran, Jeffrey Regier, Michael I. Jordan, and Nir Yosef. A joint model of unpaired data from scrna-seq and spatial transcriptomics for imputing missing gene expression measurements. ICML Workshop on Computational Biology, 2019. doi:10.48550/ARXIV.1905.02269.")\].

Parameters:
**dim_input_list** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
List of number of input genes for each dataset. If
the datasets have different sizes, the dataloader will loop on the smallest until it reaches the size of the longest one

**total_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Total number of different genes

**indices_mappings** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`slice`](https://docs.python.org/3/builtins/functions.html#slice "(in Python v3.15)")\]
list of mapping the model inputs to the model output Eg: `[[0,2], [0,1,3,2]]` means the first dataset has 2 genes that will be reconstructed at location `[0,2]` the second dataset has 4 genes that will be reconstructed at `[0,1,3,2]`

**gene_likelihoods** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]
list of distributions to use in the generative process ‘zinb’, ‘nb’, ‘poisson’

**model_library_bools** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\]
model or not library size with a latent variable or use observed values

**library_log_means** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]
List of 1 x n_batch array of means of the log library sizes. Parameterizes prior on library size if not using observed library sizes.

**library_log_vars** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]
List of 1 x n_batch array of variances of the log library sizes. Parameterizes prior on library size if not using observed library sizes.

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
dimension of latent space

**n_layers_encoder_individual** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
number of individual layers in the encoder

**n_layers_encoder_shared** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
number of shared layers in the encoder

**dim_hidden_encoder** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `64`)
dimension of the hidden layers in the encoder

**n_layers_decoder_individual** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
number of layers that are conditionally batchnormed in the encoder

**n_layers_decoder_shared** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
number of shared layers in the decoder

**dim_hidden_decoder_individual** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `64`)
dimension of the individual hidden layers in the decoder

**dim_hidden_decoder_shared** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `64`)
dimension of the shared hidden layers in the decoder

**dropout_rate_encoder** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.2`)
dropout encoder

**dropout_rate_decoder** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.2`)
dropout decoder

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
total number of batches

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
total number of labels

**dispersion** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'gene-batch'`)
See `vae.py`

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Log(data+1) prior to encoding for numerical stability. Not normalization.

## Attributes table

|                                                                                      |     |
|--------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.gimvi.JVAE.training "scvi.external.gimvi.JVAE.training") |     |

## Methods table

|                                                                                                                                                               |                                                              |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| [`generative`](#scvi.external.gimvi.JVAE.generative "scvi.external.gimvi.JVAE.generative")(z, library\[, batch_index, y, ...\])                               | Run the generative model.                                    |
| [`get_sample_rate`](#scvi.external.gimvi.JVAE.get_sample_rate "scvi.external.gimvi.JVAE.get_sample_rate")(x, batch_index, \*\_, \*\*\_\_)                     | Get the sample rate for the model.                           |
| [`inference`](#scvi.external.gimvi.JVAE.inference "scvi.external.gimvi.JVAE.inference")(x\[, mode, n_samples, batch_index\])                                  | Run the inference model.                                     |
| [`loss`](#scvi.external.gimvi.JVAE.loss "scvi.external.gimvi.JVAE.loss")(tensors, inference_outputs, ...\[, ...\])                                            | Return the reconstruction loss and the Kullback divergences. |
| [`reconstruction_loss`](#scvi.external.gimvi.JVAE.reconstruction_loss "scvi.external.gimvi.JVAE.reconstruction_loss")(x, px_rate, px_r, ...)                  | Compute the reconstruction loss.                             |
| [`sample_from_posterior_l`](#scvi.external.gimvi.JVAE.sample_from_posterior_l "scvi.external.gimvi.JVAE.sample_from_posterior_l")(x\[, mode, deterministic\]) | Sample the tensor of library sizes from the posterior.       |
| [`sample_from_posterior_z`](#scvi.external.gimvi.JVAE.sample_from_posterior_z "scvi.external.gimvi.JVAE.sample_from_posterior_z")(x\[, mode, deterministic\]) | Sample tensor of latent values from the posterior.           |
| [`sample_rate`](#scvi.external.gimvi.JVAE.sample_rate "scvi.external.gimvi.JVAE.sample_rate")(x, mode, batch_index\[, y, ...\])                               | Returns the tensor of scaled frequencies of expression.      |
| [`sample_scale`](#scvi.external.gimvi.JVAE.sample_scale "scvi.external.gimvi.JVAE.sample_scale")(x, mode, batch_index\[, y, ...\])                            | Return the tensor of predicted frequencies of expression.    |

## Attributes

JVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

JVAE.generative(*z*, *library*, *batch_index=None*, *y=None*, *mode=0*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L411-L450)
Run the generative model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

JVAE.get_sample_rate(*x*, *batch_index*, *\*\_*, *\*\*\_\_*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L274-L276)
Get the sample rate for the model.

<!-- -->

JVAE.inference(*x*, *mode=0*, *n_samples=1*, *batch_index=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L384-L409)
Run the inference model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

JVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *mode=None*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L452-L529)
Return the reconstruction loss and the Kullback divergences.

Parameters:
**x**
tensor of values with shape `(batch_size, n_input)` or `(batch_size, n_input_fish)` depending on the mode

**batch_index**
array that indicates which batch the cells belong to with shape `batch_size`

**y**
tensor of cell-types labels with shape (batch_size, n_labels)

**mode** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
indicates which head/tail to use in the joint network

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

Returns:
the reconstruction loss and the Kullback divergences

<!-- -->

JVAE.reconstruction_loss(*x*, *px_rate*, *px_r*, *px_dropout*, *mode*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L345-L365)
Compute the reconstruction loss.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

JVAE.sample_from_posterior_l(*x*, *mode=None*, *deterministic=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L204-L229)
Sample the tensor of library sizes from the posterior.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor of values with shape `(batch_size, n_input)` or `(batch_size, n_input_fish)` depending on the mode

**mode** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
head id to use in the encoder

**deterministic** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
bool - whether to sample or not

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
type tensor of shape `(batch_size, 1)`

<!-- -->

JVAE.sample_from_posterior_z(*x*, *mode=None*, *deterministic=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L173-L202)
Sample tensor of latent values from the posterior.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor of values with shape `(batch_size, n_input)`

**mode** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
head id to use in the encoder

**deterministic** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
bool - whether to sample or not

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
type tensor of shape `(batch_size, n_latent)`

<!-- -->

JVAE.sample_rate(*x*, *mode*, *batch_index*, *y=None*, *deterministic=False*, *decode_mode=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L303-L343)
Returns the tensor of scaled frequencies of expression.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor of values with shape `(batch_size, n_input)` or `(batch_size, n_input_fish)` depending on the mode

**y** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
tensor of cell-types labels with shape `(batch_size, n_labels)`

**mode** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
int encode mode (which input head to use in the model)

**batch_index** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
array that indicates which batch the cells belong to with shape `batch_size`

**deterministic** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
bool - whether to sample or not

**decode_mode** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
int use to a decode mode different from encoding mode

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
type tensor of means of the scaled frequencies

<!-- -->

JVAE.sample_scale(*x*, *mode*, *batch_index*, *y=None*, *deterministic=False*, *decode_mode=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/gimvi/_module.py#L231-L271)
Return the tensor of predicted frequencies of expression.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
tensor of values with shape `(batch_size, n_input)` or `(batch_size, n_input_fish)` depending on the mode

**mode** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
int encode mode (which input head to use in the model)

**batch_index** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
array that indicates which batch the cells belong to with shape `batch_size`

**y** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
tensor of cell-types labels with shape `(batch_size, n_labels)`

**deterministic** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
bool - whether to sample or not

**decode_mode** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
int use to a decode mode different from encoding mode

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
type tensor of predicted expression
