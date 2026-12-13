# scvi.module.VAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html

# scvi.module.VAE

class scvi.module.VAE(*n_input*, *n_batch=0*, *n_labels=0*, *n_hidden=128*, *n_latent=10*, *n_layers=1*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *dropout_rate=0.1*, *dispersion='gene'*, *log_variational=True*, *gene_likelihood='zinb'*, *latent_distribution='normal'*, *encode_covariates=False*, *deeply_inject_covariates=True*, *batch_representation='one-hot'*, *use_batch_norm='both'*, *use_layer_norm='none'*, *use_size_factor_key=False*, *use_observed_lib_size=True*, *extra_payload_autotune=False*, *library_log_means=None*, *library_log_vars=None*, *var_activation=None*, *extra_encoder_kwargs=None*, *extra_decoder_kwargs=None*, *batch_embedding_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vae.py#L32-L749)
Bases: [`EmbeddingModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html#scvi.module.base.EmbeddingModuleMixin "scvi.module.base._embedding_mixin.EmbeddingModuleMixin"), [`BaseMinifiedModeModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseMinifiedModeModuleClass.html#scvi.module.base.BaseMinifiedModeModuleClass "scvi.module.base._base_module.BaseMinifiedModeModuleClass")

Variational auto-encoder \[[Lopez *et al.*, 2018](https://docs.scvi-tools.org/en/stable/references.html#id24 "Romain Lopez, Jeffrey Regier, Michael B. Cole, Michael I. Jordan, and Nir Yosef. Deep generative modeling for single-cell transcriptomics. Nature Methods, 15(12):1053–1058, November 2018. doi:10.1038/s41592-018-0229-2.")\].

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input features.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches. If `0`, no batch correction is performed.

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of labels.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer. Passed into [`Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder") and [`DecoderSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderSCVI.html#scvi.nn.DecoderSCVI "scvi.nn.DecoderSCVI").

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the latent space.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers. Passed into [`Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder") and [`DecoderSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderSCVI.html#scvi.nn.DecoderSCVI "scvi.nn.DecoderSCVI").

**n_continuous_cov** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of continuous covariates.

**n_cats_per_cov** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A list of integers containing the number of categories for each categorical covariate.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate. Passed into [`Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder") but not [`DecoderSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderSCVI.html#scvi.nn.DecoderSCVI "scvi.nn.DecoderSCVI").

**dispersion** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gene'`, `'gene-batch'`, `'gene-label'`, `'gene-cell'`\] (default: `'gene'`)
Flexibility of the dispersion parameter when `gene_likelihood` is either `"nb"` or `"zinb"`. One of the following:

- `"gene"`: parameter is constant per gene across cells.

- `"gene-batch"`: parameter is constant per gene per batch.

- `"gene-label"`: parameter is constant per gene per label.

- `"gene-cell"`: parameter is constant per gene per cell.

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, use [`log1p()`](https://docs.pytorch.org/docs/master/generated/torch.log1p.html#torch.log1p "(in PyTorch main (2.13.0a0+git7e49a76 ))") on input data before encoding for numerical stability (not normalization).

**gene_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'zinb'`, `'nb'`, `'poisson'`, `'normal'`\] (default: `'zinb'`)
Distribution to use for reconstruction in the generative process. One of the following:

- `"nb"`: [`NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions.NegativeBinomial").

- `"zinb"`: [`ZeroInflatedNegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html#scvi.distributions.ZeroInflatedNegativeBinomial "scvi.distributions.ZeroInflatedNegativeBinomial").

- `"poisson"`: [`Poisson`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.Poisson.html#scvi.distributions.Poisson "scvi.distributions.Poisson").

- `"normal"`: [`Normal`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.normal.Normal "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**latent_distribution** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'normal'`, `'ln'`\] (default: `'normal'`)
Distribution to use for the latent space. One of the following:

- `"normal"`: isotropic normal.

- `"ln"`: logistic normal with normal params N(0, 1).

**encode_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, covariates are concatenated to gene expression prior to passing through the encoder(s). Else, only the gene expression is used.

**deeply_inject_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True` and `n_layers > 1`, covariates are concatenated to the outputs of hidden layers in the encoder(s) (if `encoder_covariates` is `True`) and the decoder prior to passing through the next layer.

**batch_representation** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'one-hot'`, `'embedding'`\] (default: `'one-hot'`)
Method for encoding batch information. One of the following:

- `"one-hot"`: represent batches with one-hot encodings.

- `"embedding"`: represent batches with continuously-valued embeddings using [`Embedding`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html#scvi.nn.Embedding "scvi.nn.Embedding").

Note that batch representations are only passed into the encoder(s) if `encode_covariates` is `True`.

**use_batch_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
Specifies where to use [`BatchNorm1d`](https://docs.pytorch.org/docs/master/generated/torch.nn.BatchNorm1d.html#torch.nn.BatchNorm1d "(in PyTorch main (2.13.0a0+git7e49a76 ))") in the model. One of the following:

- `"none"`: don’t use batch norm in either encoder(s) or decoder.

- `"encoder"`: use batch norm only in the encoder(s).

- `"decoder"`: use batch norm only in the decoder.

- `"both"`: use batch norm in both encoder(s) and decoder.

Note: if `use_layer_norm` is also specified, both will be applied (first [`BatchNorm1d`](https://docs.pytorch.org/docs/master/generated/torch.nn.BatchNorm1d.html#torch.nn.BatchNorm1d "(in PyTorch main (2.13.0a0+git7e49a76 ))"), then [`LayerNorm`](https://docs.pytorch.org/docs/master/generated/torch.nn.LayerNorm.html#torch.nn.LayerNorm "(in PyTorch main (2.13.0a0+git7e49a76 ))")).

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'none'`)
Specifies where to use [`LayerNorm`](https://docs.pytorch.org/docs/master/generated/torch.nn.LayerNorm.html#torch.nn.LayerNorm "(in PyTorch main (2.13.0a0+git7e49a76 ))") in the model. One of the following:

- `"none"`: don’t use layer norm in either encoder(s) or decoder.

- `"encoder"`: use layer norm only in the encoder(s).

- `"decoder"`: use layer norm only in the decoder.

- `"both"`: use layer norm in both encoder(s) and decoder.

Note: if `use_batch_norm` is also specified, both will be applied (first [`BatchNorm1d`](https://docs.pytorch.org/docs/master/generated/torch.nn.BatchNorm1d.html#torch.nn.BatchNorm1d "(in PyTorch main (2.13.0a0+git7e49a76 ))"), then [`LayerNorm`](https://docs.pytorch.org/docs/master/generated/torch.nn.LayerNorm.html#torch.nn.LayerNorm "(in PyTorch main (2.13.0a0+git7e49a76 ))")).

**use_size_factor_key** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, use the [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.14.0)") column as defined by the `size_factor_key` parameter in the model’s `setup_anndata` method as the scaling factor in the mean of the conditional distribution. Takes priority over `use_observed_lib_size`.

**use_observed_lib_size** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, use the observed library size for RNA as the scaling factor in the mean of the conditional distribution.

**extra_payload_autotune** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, will return extra matrices in the loss output to be used during autotune

**library_log_means** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") of shape `(1, n_batch)` of means of the log library sizes that parameterize the prior on library size if `use_size_factor_key` is `False` and `use_observed_lib_size` is `False`.

**library_log_vars** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") of shape `(1, n_batch)` of variances of the log library sizes that parameterize the prior on library size if `use_size_factor_key` is `False` and `use_observed_lib_size` is `False`.

**var_activation** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\], [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] (default: `None`)
Callable used to ensure positivity of the variance of the variational distribution. Passed into [`Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder"). Defaults to [`exp()`](https://docs.pytorch.org/docs/master/generated/torch.exp.html#torch.exp "(in PyTorch main (2.13.0a0+git7e49a76 ))").

**extra_encoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments passed into [`Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder").

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments passed into [`DecoderSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderSCVI.html#scvi.nn.DecoderSCVI "scvi.nn.DecoderSCVI").

**batch_embedding_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`Embedding`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html#scvi.nn.Embedding "scvi.nn.Embedding") if `batch_representation` is set to `"embedding"`.

## Attributes table

|                                                                    |     |
|--------------------------------------------------------------------|-----|
| [`training`](#scvi.module.VAE.training "scvi.module.VAE.training") |     |

## Methods table

|                                                                                                             |                                                                         |
|-------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| [`generative`](#scvi.module.VAE.generative "scvi.module.VAE.generative")(z, library, batch_index\[, ...\])  | Run the generative process.                                             |
| [`loss`](#scvi.module.VAE.loss "scvi.module.VAE.loss")(tensors, inference_outputs, ...\[, ...\])            | Compute the loss.                                                       |
| [`marginal_ll`](#scvi.module.VAE.marginal_ll "scvi.module.VAE.marginal_ll")(tensors, n_mc_samples\[, ...\]) | Compute the marginal log-likelihood of the data under the model.        |
| [`sample`](#scvi.module.VAE.sample "scvi.module.VAE.sample")(tensors\[, n_samples, ...\])                   | Generate predictive samples from the posterior predictive distribution. |

## Attributes

VAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

VAE.generative(*z*, *library*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *size_factor=None*, *y=None*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vae.py#L446-L550)
Run the generative process.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]

<!-- -->

VAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vae.py#L552-L603)
Compute the loss.

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")

<!-- -->

VAE.marginal_ll(*tensors*, *n_mc_samples*, *return_mean=False*, *n_mc_samples_per_pass=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vae.py#L665-L749)
Compute the marginal log-likelihood of the data under the model.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Dictionary of tensors passed into `VAE.forward`.

**n_mc_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of Monte Carlo samples to use for the estimation of the marginal log-likelihood.

**return_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to return the mean of marginal likelihoods over cells.

**n_mc_samples_per_pass** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of Monte Carlo samples to use per pass. This is useful to avoid memory issues.

<!-- -->

VAE.sample(*tensors*, *n_samples=1*, *max_poisson_rate=100000000.0*, *generative_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vae.py#L605-L663)
Generate predictive samples from the posterior predictive distribution.

The posterior predictive distribution is denoted as \\p(\hat{x} \mid x)\\, where \\x\\ is the input data and \\\hat{x}\\ is the sampled data.

We sample from this distribution by first sampling `n_samples` times from the posterior distribution \\q(z \mid x)\\ for a given observation, and then sampling from the likelihood \\p(\hat{x} \mid z)\\ for each of these.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Dictionary of tensors passed into `VAE.forward`.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of Monte Carlo samples to draw from the distribution for each observation.

**max_poisson_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `100000000.0`)
The maximum value to which to clip the `rate` parameter of [`Poisson`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.Poisson.html#scvi.distributions.Poisson "scvi.distributions.Poisson"). Avoids numerical sampling issues when the parameter is very large due to the variance of the distribution.

**generative_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `generative()` in fwd pass

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
Tensor on CPU with shape `(n_obs, n_vars)` if `n_samples == 1`, else `(n_obs, n_vars,)`.
