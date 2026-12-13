# scvi.external.cytovi.CytoVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.cytovi.CytoVAE.html

# scvi.external.cytovi.CytoVAE

class scvi.external.cytovi.CytoVAE(*n_input*, *n_batch=0*, *n_labels=0*, *n_hidden=128*, *n_latent=10*, *n_layers=1*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *dropout_rate=0.1*, *log_variational=False*, *protein_likelihood='normal'*, *latent_distribution='normal'*, *encode_covariates=False*, *deeply_inject_covariates=True*, *use_batch_norm='both'*, *use_layer_norm='none'*, *var_activation=None*, *encoder_marker_mask=None*, *extra_encoder_kwargs=None*, *extra_decoder_kwargs=None*, *scale_activation=None*, *prior_mixture=True*, *prior_mixture_k=20*, *prior_label_weight=10*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cytovi/_module.py#L19-L447)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Variational auto-encoder model for Cytometry.

This is an implementation of the CytoVI model.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input proteins.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches, if 0, no batch correction is performed. Default is 0.

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of labels. Default is 0.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer. Default is 128.

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the latent space. Default is 10.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers used for encoder and decoder NNs. Default is 1.

**n_continuous_cov** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of continuous covariates. Default is 0.

**n_cats_per_cov** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of categories for each extra categorical covariate. Default is None.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks. Default is 0.1.

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Log(data+1) prior to encoding for numerical stability. Not normalization. Default is False.

**protein_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'normal'`, `'beta'`\] (default: `'normal'`)
One of the following protein likelihood distributions: \* `'normal'` - Normal distribution \* `'beta'` - Beta distribution Default is “normal”.

**latent_distribution** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'normal'`, `'ln'`\] (default: `'normal'`)
One of the following latent space distributions: \* `'normal'` - Isotropic normal \* `'ln'` - Logistic normal with normal params N(0, 1) Default is “normal”.

**encode_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to concatenate covariates to expression in encoder. Default is False.

**deeply_inject_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to concatenate covariates into output of hidden layers in encoder/decoder. This option only applies when `n_layers` \> 1. The covariates are concatenated to the input of subsequent hidden layers. Default is True.

**use_batch_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
Whether to use batch norm in layers. Default is “both”.

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'none'`)
Whether to use layer norm in layers. Default is “none”.

**var_activation** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Callable used to ensure positivity of the variational distributions’ variance. When `None`, defaults to `torch.exp`. Default is None.

**encoder_marker_mask** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
List of indices to select specific markers for the encoder. Default is None.

**extra_encoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments for the encoder. Default is None.

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments for the decoder. Default is None.

**scale_activation** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'softplus'`, [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Activation function for scaling factors. Default is None.

**prior_mixture** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `True`)
Whether to use a mixture of gaussian prior. Default is True.

**prior_mixture_k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)
Number of components in the mixture of gaussian prior. Default is 20.

**prior_label_weight** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `10`)
Weight for the prior label. Default is 10.

## Attributes table

|                                                                                              |     |
|----------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.cytovi.CytoVAE.training "scvi.external.cytovi.CytoVAE.training") |     |

## Methods table

|                                                                                                                                        |                                                                          |
|----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| [`generative`](#scvi.external.cytovi.CytoVAE.generative "scvi.external.cytovi.CytoVAE.generative")(z, batch_index\[, cont_covs, ...\]) | Runs the generative model.                                               |
| [`inference`](#scvi.external.cytovi.CytoVAE.inference "scvi.external.cytovi.CytoVAE.inference")(x, batch_index\[, cont_covs, ...\])    | High level inference method.                                             |
| [`loss`](#scvi.external.cytovi.CytoVAE.loss "scvi.external.cytovi.CytoVAE.loss")(tensors, inference_outputs, ...\[, ...\])             | Computes the loss function for the model.                                |
| [`marginal_ll`](#scvi.external.cytovi.CytoVAE.marginal_ll "scvi.external.cytovi.CytoVAE.marginal_ll")(tensors, n_mc_samples)           | Computes the marginal log likelihood of the model.                       |
| [`sample`](#scvi.external.cytovi.CytoVAE.sample "scvi.external.cytovi.CytoVAE.sample")(tensors\[, n_samples\])                         | Generate observation samples from the posterior predictive distribution. |

## Attributes

CytoVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

CytoVAE.generative(*z*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *y=None*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cytovi/_module.py#L254-L323)
Runs the generative model.

<!-- -->

CytoVAE.inference(*x*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cytovi/_module.py#L228-L252)
High level inference method.

Runs the inference (encoder) model.

<!-- -->

CytoVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cytovi/_module.py#L325-L373)
Computes the loss function for the model.

<!-- -->

CytoVAE.marginal_ll(*tensors*, *n_mc_samples*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cytovi/_module.py#L418-L447)
Computes the marginal log likelihood of the model.

<!-- -->

CytoVAE.sample(*tensors*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cytovi/_module.py#L375-L416)
Generate observation samples from the posterior predictive distribution.

The posterior predictive distribution is written as \\p(\hat{x} \mid x)\\.

Parameters:
**tensors**
Tensors dict

**n_samples** default: `1`
Number of required samples for each cell

**library_size**
Library size to scale samples to

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

Returns:
x_new : [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") tensor with shape (n_cells, n_genes, n_samples)
