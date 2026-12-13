# scvi.external.methylvi.METHYLVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.METHYLVAE.html

# scvi.external.methylvi.METHYLVAE

class scvi.external.methylvi.METHYLVAE(*n_input*, *contexts*, *num_features_per_context*, *n_batch=0*, *n_cats_per_cov=None*, *n_hidden=128*, *n_latent=10*, *n_layers=1*, *dropout_rate=0.1*, *log_variational=True*, *likelihood='betabinomial'*, *dispersion='region'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylvi_module.py#L20-L281)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass"), [`BSSeqModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.BSSeqModuleMixin.html#scvi.external.methylvi.BSSeqModuleMixin "scvi.external.methylvi._base_components.BSSeqModuleMixin")

PyTorch module for methylVI.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Total number of input genomic regions

**contexts** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]
List of methylation contexts (e.g. \[“mCG”, “mCH”\])

**num_features_per_context** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]
Number of features corresponding to each context

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches, if 0, no batch correction is performed

**n_cats_per_cov** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of categories for each extra categorical covariate

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the latent space

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers used for encoder and decoder NNs

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Log(data+1) prior to encoding for numerical stability. Not normalization.

**likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'betabinomial'`, `'binomial'`\] (default: `'betabinomial'`)
One of \* `'betabinomial'` - BetaBinomial distribution \* `'binomial'` - Binomial distribution

**dispersion** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'region'`, `'region-cell'`\] (default: `'region'`)
One of the following \* `'region'` - dispersion parameter of BetaBinomial is constant per region across cells \* `'region-cell'` - dispersion can differ for every region in every cell

## Attributes table

|                                                                                                      |     |
|------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.methylvi.METHYLVAE.training "scvi.external.methylvi.METHYLVAE.training") |     |

## Methods table

|                                                                                                                                                  |                                                                          |
|--------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| [`generative`](#scvi.external.methylvi.METHYLVAE.generative "scvi.external.methylvi.METHYLVAE.generative")(z, batch_index\[, cat_covs\])         | Runs the generative model.                                               |
| [`inference`](#scvi.external.methylvi.METHYLVAE.inference "scvi.external.methylvi.METHYLVAE.inference")(mc, cov, batch_index\[, cat_covs, ...\]) | High level inference method.                                             |
| [`loss`](#scvi.external.methylvi.METHYLVAE.loss "scvi.external.methylvi.METHYLVAE.loss")(tensors, inference_outputs, ...\[, ...\])               | Loss function.                                                           |
| [`sample`](#scvi.external.methylvi.METHYLVAE.sample "scvi.external.methylvi.METHYLVAE.sample")(tensors\[, n_samples\])                           | Generate observation samples from the posterior predictive distribution. |

## Attributes

METHYLVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

METHYLVAE.generative(*z*, *batch_index*, *cat_covs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylvi_module.py#L176-L193)
Runs the generative model.

<!-- -->

METHYLVAE.inference(*mc*, *cov*, *batch_index*, *cat_covs=None*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylvi_module.py#L150-L174)
High level inference method.

Runs the inference (encoder) model.

<!-- -->

METHYLVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylvi_module.py#L195-L224)
Loss function.

<!-- -->

METHYLVAE.sample(*tensors*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylvi_module.py#L226-L281)
Generate observation samples from the posterior predictive distribution.

The posterior predictive distribution is written as \\p(\hat{x} \mid x)\\.

Parameters:
**tensors**
Tensors dict

**n_samples** default: `1`
Number of required samples for each cell

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

Returns:
x_new tensor with shape (n_cells, n_regions, n_samples)
