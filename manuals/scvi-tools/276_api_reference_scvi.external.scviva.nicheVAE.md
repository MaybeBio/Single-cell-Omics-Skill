# scvi.external.scviva.nicheVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.scviva.nicheVAE.html

# scvi.external.scviva.nicheVAE

class scvi.external.scviva.nicheVAE(*n_input*, *n_output_niche*, *n_batch=0*, *n_labels=0*, *n_hidden=128*, *n_latent=10*, *n_layers=1*, *n_layers_niche=1*, *n_layers_compo=1*, *n_hidden_niche=128*, *n_hidden_compo=128*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *dropout_rate=0.1*, *dispersion='gene'*, *log_variational=True*, *gene_likelihood='poisson'*, *latent_distribution='normal'*, *niche_likelihood='gaussian'*, *cell_rec_weight=1.0*, *latent_kl_weight=1.0*, *spatial_weight=10*, *prior_mixture=False*, *prior_mixture_k=20*, *semisupervised=True*, *linear_classifier=True*, *inpute_covariates_niche_decoder=True*, *encode_covariates=False*, *deeply_inject_covariates=True*, *batch_representation='one-hot'*, *use_batch_norm='none'*, *use_layer_norm='both'*, *use_size_factor_key=False*, *use_observed_lib_size=True*, *library_log_means=None*, *library_log_vars=None*, *batch_embedding_kwargs=None*, *extra_decoder_kwargs=None*, *extra_encoder_kwargs=None*, *\*\*vae_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/_module.py#L32-L618)
Bases: [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module._vae.VAE")

Variational auto-encoder with niche decoders \[[Levy *et al.*, 2025](https://docs.scvi-tools.org/en/stable/references.html#id41 "Nathan Levy, Florian Ingelfinger, Artemii Bakulin, Giacomo Cinnirella, Pierre Boyeau, Boaz Nadler, Can Ergen, and Nir Yosef. Scviva: a probabilistic framework for representation of cells and their environments in spatial transcriptomics. biorxiv, June 2025. doi:10.1101/2025.06.01.657182.")\].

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

**n_layers_niche** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers in the niche state decoder.

**n_layers_compo** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers in the composition decoder.

**n_hidden_niche** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer in the niche state decoder.

**n_hidden_compo** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer in the composition decoder.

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

**gene_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'zinb'`, `'nb'`, `'poisson'`\] (default: `'poisson'`)
Distribution to use for reconstruction in the generative process. One of the following:

- `"nb"`: [`NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions.NegativeBinomial").

- `"zinb"`: [`ZeroInflatedNegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html#scvi.distributions.ZeroInflatedNegativeBinomial "scvi.distributions.ZeroInflatedNegativeBinomial").

- `"poisson"`: [`Poisson`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.Poisson.html#scvi.distributions.Poisson "scvi.distributions.Poisson").

**latent_distribution** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'normal'`, `'ln'`\] (default: `'normal'`)
Distribution to use for the latent space. One of the following:

- `"normal"`: isotropic normal.

- `"ln"`: logistic normal with normal params N(0, 1).

**niche_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'poisson'`, `'gaussian'`\] (default: `'gaussian'`)
Distribution to use for the niche state. One of the following:

- `"poisson"`: [`Poisson`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.poisson.Poisson "(in PyTorch main (2.13.0a0+git7e49a76 ))").

- `"gaussian"`: [`Normal`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.normal.Normal "(in PyTorch main (2.13.0a0+git7e49a76 ))").

Default is `"gaussian"` and Poisson should be used if the niche state is count data.

**cell_rec_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Weight of the cell reconstruction loss.

**latent_kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Weight of the latent KL divergence.

**spatial_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `10`)
Weight of the spatial losses

**prior_mixture** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, use a mixture of Gaussians for the latent space. Else, use unimodal Gaussian.

**prior_mixture_k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)
Number of components in the Gaussian mixture.

**semisupervised** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, use a classifier to predict cell type labels from the latent space.

**linear_classifier** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, use a linear classifier. Else, use a neural network.

**inpute_covariates_niche_decoder** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, covariates are concatenated to the input of the niche state decoder.

**encode_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, covariates are concatenated to gene expression prior to passing through the encoder(s). Else, only gene expression is used.

**deeply_inject_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True` and `n_layers > 1`, covariates are concatenated to the outputs of hidden layers in the encoder(s) (if `encoder_covariates` is `True`) and the decoder prior to passing through the next layer.

**batch_representation** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'one-hot'`, `'embedding'`\] (default: `'one-hot'`)
Method for encoding batch information. One of the following:

- `"one-hot"`: represent batches with one-hot encodings.

- `"embedding"`: represent batches with continuously-valued embeddings using [`Embedding`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html#scvi.nn.Embedding "scvi.nn.Embedding").

Note that batch representations are only passed into the encoder(s) if `encode_covariates` is `True`.

**use_batch_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'none'`)
Specifies where to use [`BatchNorm1d`](https://docs.pytorch.org/docs/master/generated/torch.nn.BatchNorm1d.html#torch.nn.BatchNorm1d "(in PyTorch main (2.13.0a0+git7e49a76 ))") in the model. One of the following:

- `"none"`: don’t use batch norm in either encoder(s) or decoder.

- `"encoder"`: use batch norm only in the encoder(s).

- `"decoder"`: use batch norm only in the decoder.

- `"both"`: use batch norm in both encoder(s) and decoder.

Note: if `use_layer_norm` is also specified, both will be applied (first [`BatchNorm1d`](https://docs.pytorch.org/docs/master/generated/torch.nn.BatchNorm1d.html#torch.nn.BatchNorm1d "(in PyTorch main (2.13.0a0+git7e49a76 ))"), then [`LayerNorm`](https://docs.pytorch.org/docs/master/generated/torch.nn.LayerNorm.html#torch.nn.LayerNorm "(in PyTorch main (2.13.0a0+git7e49a76 ))")).

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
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

**library_log_means** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") of shape `(1, n_batch)` of means of the log library sizes that parameterize the prior on library size if `use_size_factor_key` is `False` and `use_observed_lib_size` is `False`.

**library_log_vars** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") of shape `(1, n_batch)` of variances of the log library sizes that parameterize the prior on library size if `use_size_factor_key` is `False` and `use_observed_lib_size` is `False`.

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional keyword arguments passed into [`DecoderSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderSCVI.html#scvi.nn.DecoderSCVI "scvi.nn.DecoderSCVI").

**batch_embedding_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`Embedding`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html#scvi.nn.Embedding "scvi.nn.Embedding") if `batch_representation` is set to `"embedding"`.

Notes

Lifecycle: argument `batch_representation` is experimental in v1.2.

## Attributes table

|                                                                                                |     |
|------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.scviva.nicheVAE.training "scvi.external.scviva.nicheVAE.training") |     |

## Methods table

|                                                                                                                                        |                             |
|----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| [`generative`](#scvi.external.scviva.nicheVAE.generative "scvi.external.scviva.nicheVAE.generative")(z, library, batch_index\[, ...\]) | Run the generative process. |
| [`loss`](#scvi.external.scviva.nicheVAE.loss "scvi.external.scviva.nicheVAE.loss")(tensors, inference_outputs, ...\[, ...\])           | Compute the loss.           |

## Attributes

nicheVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

nicheVAE.generative(*z*, *library*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *size_factor=None*, *y=None*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/_module.py#L361-L509)
Run the generative process.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]

<!-- -->

nicheVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *classification_ratio=50*, *epsilon=1e-06*, *n_samples_mixture=10*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/_module.py#L511-L618)
Compute the loss.

Return type:
[`NicheLossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.scviva.NicheLossOutput.html#scvi.external.scviva.NicheLossOutput "scvi.external.scviva._module.NicheLossOutput")
