# scvi.external.totalanvi.TOTALANVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.totalanvi.TOTALANVAE.html

# scvi.external.totalanvi.TOTALANVAE

class scvi.external.totalanvi.TOTALANVAE(*n_input_genes*, *n_input_proteins*, *n_batch=1*, *n_labels=1*, *n_hidden=256*, *n_latent=20*, *n_layers_encoder=2*, *n_layers_decoder=1*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *dropout_rate_decoder=0.2*, *dropout_rate_encoder=0.2*, *gene_dispersion='gene'*, *protein_dispersion='protein'*, *log_variational=True*, *gene_likelihood='nb'*, *latent_distribution='normal'*, *protein_batch_mask=None*, *encode_covariates=True*, *protein_background_prior_mean=None*, *protein_background_prior_scale=None*, *use_size_factor_key=False*, *use_observed_lib_size=True*, *extra_payload_autotune=False*, *library_log_means=None*, *library_log_vars=None*, *n_panel=None*, *panel_key='batch'*, *use_batch_norm='both'*, *use_layer_norm='none'*, *extra_encoder_kwargs=None*, *extra_decoder_kwargs=None*, *y_prior=None*, *labels_groups=None*, *linear_classifier=False*, *classifier_parameters=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/totalanvi/_module.py#L22-L445)
Bases: [`SupervisedModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html#scvi.module.base.SupervisedModuleClass "scvi.module.base._base_module.SupervisedModuleClass"), [`TOTALVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.TOTALVAE.html#scvi.module.TOTALVAE "scvi.module._totalvae.TOTALVAE")

Total variational inference for CITE-seq data.

Implements a combination of scANVI and totalVI model of \[[Gayoso *et al.*, 2021](https://docs.scvi-tools.org/en/stable/references.html#id20 "Adam Gayoso, Zoë Steier, Romain Lopez, Jeffrey Regier, Kristopher L. Nazor, Aaron Streets, and Nir Yosef. Joint probabilistic modeling of single-cell multi-omic data with totalVI. Nature Methods, 18(3):272–282, February 2021. doi:10.1038/s41592-020-01050-x.")\].

Parameters:
**n_input_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**n_input_proteins** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input proteins

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of batches

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of labels

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Number of nodes per hidden layer for encoder and decoder

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)
Dimensionality of the latent space

**n_layers**
Number of hidden layers used for encoder and decoder NNs

**n_continuous_cov** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of continuous covariates

**n_cats_per_cov** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of categories for each extra categorical covariate

**dropout_rate**
Dropout rate for neural networks

**gene_dispersion** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gene'`, `'gene-batch'`, `'gene-label'`\] (default: `'gene'`)
One of the following

- `'gene'` - genes_dispersion parameter of NB is constant per gene across cells

- `'gene-batch'` - genes_dispersion can differ between different batches

- `'gene-label'` - genes_dispersion can differ between different labels

**protein_dispersion** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'protein'`, `'protein-batch'`, `'protein-label'`\] (default: `'protein'`)
One of the following

- `'protein'` - protein_dispersion parameter is constant per protein across cells

- `'protein-batch'` - protein_dispersion can differ between different batches NOT TESTED

- `'protein-label'` - protein_dispersion can differ between different labels NOT TESTED

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Log(data+1) prior to encoding for numerical stability. Not normalization.

**gene_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'zinb'`, `'nb'`\] (default: `'nb'`)
One of

- `'nb'` - Negative binomial distribution

- `'zinb'` - Zero-inflated negative binomial distribution

**latent_distribution** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'normal'`, `'ln'`\] (default: `'normal'`)
One of

- `'normal'` - Isotropic normal

- `'ln'` - Logistic normal with normal params N(0, 1)

**protein_batch_mask** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\] (default: `None`)
Dictionary where each key is a batch code, and value is for each protein, whether it was observed or not.

**encode_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to concatenate covariates to expression in encoder

**protein_background_prior_mean** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Array of proteins by batches, the prior initialization for the protein background mean (log scale)

**protein_background_prior_scale** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Array of proteins by batches, the prior initialization for the protein background scale (log scale)

**use_size_factor_key** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Use size_factor AnnDataField defined by the user as a scaling factor in mean of conditional distribution. Takes priority over `use_observed_lib_size`.

**use_observed_lib_size** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Use observed library size for RNA as a scaling factor in mean of conditional distribution

**extra_payload_autotune** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, returns extra matrices in the loss output to be used during autotune

**library_log_means** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
1 x n_batch array of means of the log library sizes. Parameterizes prior on library size if not using observed library size.

**library_log_vars** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
1 x n_batch array of variances of the log library sizes. Parameterizes prior on library size if not using observed library size.

**use_batch_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
Whether to use batch norm in layers.

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'none'`)
Whether to use layer norm in layers.

**extra_encoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments passed into [`EncoderTOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.EncoderTOTALVI.html#scvi.nn.EncoderTOTALVI "scvi.nn.EncoderTOTALVI").

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments passed into [`DecoderTOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderTOTALVI.html#scvi.nn.DecoderTOTALVI "scvi.nn.DecoderTOTALVI").

**linear_classifier** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, uses a single linear layer for classification instead of a multi-layer perceptron.

## Attributes table

|                                                                                                          |     |
|----------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.totalanvi.TOTALANVAE.training "scvi.external.totalanvi.TOTALANVAE.training") |     |

## Methods table

|                                                                                                                                                 |                                                              |
|-------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| [`classify`](#scvi.external.totalanvi.TOTALANVAE.classify "scvi.external.totalanvi.TOTALANVAE.classify")(x, y\[, batch_index, cont_covs, ...\]) | Forward pass through the encoder and classifier.             |
| [`loss`](#scvi.external.totalanvi.TOTALANVAE.loss "scvi.external.totalanvi.TOTALANVAE.loss")(tensors, inference_outputs, ...\[, ...\])          | Returns the reconstruction loss and the Kullback divergences |

## Attributes

TOTALANVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

TOTALANVAE.classify(*x*, *y*, *batch_index=None*, *cont_covs=None*, *cat_covs=None*, *use_posterior_mean=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/totalanvi/_module.py#L238-L291)
Forward pass through the encoder and classifier.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Tensor of shape `(n_obs, n_genes)`.

**y** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Tensor of shape `(n_obs, n_proteins)`.

**batch_index** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Tensor of shape `(n_obs,)` denoting batch indices.

**cont_covs** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Tensor of shape `(n_obs, n_continuous_covariates)`.

**cat_covs** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Tensor of shape `(n_obs, n_categorical_covariates)`.

**use_posterior_mean** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use the posterior mean of the latent distribution for classification.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
Tensor of shape `(n_obs, n_labels)` denoting logit scores per label. Before v1.1, this method by default returned probabilities per label, see \#2301 for more details.

<!-- -->

TOTALANVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *pro_recons_weight=1.0*, *kl_weight=1.0*, *labelled_tensors=None*, *classification_ratio=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/totalanvi/_module.py#L293-L445)
Returns the reconstruction loss and the Kullback divergences

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
