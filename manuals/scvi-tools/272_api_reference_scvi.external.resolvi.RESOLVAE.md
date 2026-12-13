# scvi.external.resolvi.RESOLVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.resolvi.RESOLVAE.html

# scvi.external.resolvi.RESOLVAE

class scvi.external.resolvi.RESOLVAE(*n_input*, *n_obs*, *n_neighbors*, *expression_anntorchdata*, *n_batch=0*, *n_hidden=32*, *n_hidden_encoder=128*, *n_latent=10*, *mixture_k=30*, *n_layers=2*, *n_cats_per_cov=None*, *n_labels=None*, *dropout_rate=0.05*, *dispersion='gene'*, *gene_likelihood='nb'*, *semisupervised=False*, *encode_covariates=False*, *deeply_inject_covariates=True*, *use_batch_norm='none'*, *use_layer_norm='both'*, *var_activation=None*, *classifier_parameters=None*, *prior_true_amount=1.0*, *prior_diffusion_amount=0.3*, *sparsity_diffusion=3.0*, *background_ratio=0.1*, *prior_proportions_rate=10.0*, *median_distance=1.0*, *downsample_counts_mean=None*, *downsample_counts_std=1.0*, *diffusion_eps=0.01*, *latent_distribution=None*, *size_scaling=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1075-L1329)
Bases: [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base._base_module.PyroBaseModuleClass")

Implementation of resolVI.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**n_obs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of total input cells

**n_neighbors** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of spatial neighbors to consider for diffusion.

**expression_anntorchdata** [`AnnTorchDataset`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnTorchDataset.html#scvi.data.AnnTorchDataset "scvi.data._anntorchdataset.AnnTorchDataset")
AnnTorchDataset with expression data.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches, if 0, no batch correction is performed.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `32`)
Number of nodes per hidden layer in the decoder

**n_hidden_encoder** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer in the encoder

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the latent space

**mixture_k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)
Number of components in the Mixture-of-Gaussian prior

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of hidden layers used for encoder and decoder NNs

**n_cats_per_cov** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of categories for each extra categorical covariate

**n_labels** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of cell-type labels in the dataset

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)
Dropout rate for neural networks

**dispersion** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gene'`, `'gene-batch'`\] (default: `'gene'`)
One of the following

- `'gene'` - dispersion parameter of NB is constant per gene across cells

- `'gene-batch'` - dispersion can differ between different batches

**gene_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'nb'`, `'poisson'`\] (default: `'nb'`)
One of \* `'nb'` - Negative binomial distribution \* `'poisson'` - Poisson distribution

**semi_supervised**
Whether to use a semi-supervised model

**encode_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to concatenate covariates to expression in encoder

**deeply_inject_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to concatenate covariates into output of hidden layers in encoder/decoder. This option only applies when `n_layers` \> 1. The covariates are concatenated to the input of subsequent hidden layers.

**use_batch_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'none'`)
Whether to use batch norm in layers

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
Whether to use layer norm in layers

**var_activation** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Callable used to ensure positivity of the variational distributions’ variance. When `None`, defaults to `torch.exp`.

**classifier_parameters** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Parameters for the classifier

**prior_true_amount** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Prior for true_proportion. Equals Gamma(prior_proportions_rate, prior_proportions_rate/prior_true_amount) Default is 1.0

**prior_diffusion_amount** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.3`)
Prior for diffusion_proportion. Equals Gamma(prior_proportions_rate, prior_proportions_rate/prior_diffusion_amount) Default is 0.3

**sparsity_diffusion** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `3.0`)
Prior for sparsity_diffusion. Controls the concentration of the Dirichlet distribution. Equals Gamma(prior_proportions_rate, prior_proportions_rate/sparsity_diffusion) Default is 3.0

**background_ratio** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Prior for background_proportion Equals Gamma(prior_proportions_rate, prior_proportions_rate/(10\*background_ratio\*prior_true_amount)) Default is 0.1

**prior_proportions_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `10.0`)
Rate parameter for the prior proportions.

**median_distance** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Kernel size in the RBF kernel to estimate distances between cells and neighbors.

**size_scaling** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Instead of using observed library size, use cell area and a cell-specific scaling factor.

**downsample_counts_mean** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Mean of the log-normal distribution used to downsample counts.

**downsample_counts_std** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Standard deviation of the log-normal distribution used to downsample counts.

**diffusion_eps** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.01`)
Epsilon value for diffusion. Creates an offset to stabilize training.

**encode_covariates**
Whether to concatenate covariates to expression in encoder

**latent_distribution** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Placeholder for compatibility with other models.

## Attributes table

|                                                                                                                                   |                                               |
|-----------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| [`guide`](#scvi.external.resolvi.RESOLVAE.guide "scvi.external.resolvi.RESOLVAE.guide")                                           |                                               |
| [`guide_simplified`](#scvi.external.resolvi.RESOLVAE.guide_simplified "scvi.external.resolvi.RESOLVAE.guide_simplified")          |                                               |
| [`list_obs_plate_vars`](#scvi.external.resolvi.RESOLVAE.list_obs_plate_vars "scvi.external.resolvi.RESOLVAE.list_obs_plate_vars") | Simplified plates adopted from Cell2location. |
| [`model`](#scvi.external.resolvi.RESOLVAE.model "scvi.external.resolvi.RESOLVAE.model")                                           |                                               |
| [`model_corrected`](#scvi.external.resolvi.RESOLVAE.model_corrected "scvi.external.resolvi.RESOLVAE.model_corrected")             |                                               |
| [`model_residuals`](#scvi.external.resolvi.RESOLVAE.model_residuals "scvi.external.resolvi.RESOLVAE.model_residuals")             |                                               |
| [`model_simplified`](#scvi.external.resolvi.RESOLVAE.model_simplified "scvi.external.resolvi.RESOLVAE.model_simplified")          |                                               |
| [`model_unconditioned`](#scvi.external.resolvi.RESOLVAE.model_unconditioned "scvi.external.resolvi.RESOLVAE.model_unconditioned") |                                               |
| [`training`](#scvi.external.resolvi.RESOLVAE.training "scvi.external.resolvi.RESOLVAE.training")                                  |                                               |

## Methods table

## Attributes

RESOLVAE.guide[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1310-L1312)

<!-- -->

RESOLVAE.guide_simplified[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1314-L1316)

<!-- -->

RESOLVAE.list_obs_plate_vars[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1318-L1329)
Simplified plates adopted from Cell2location.

1.  “name” - the name of observation/minibatch plate;

2.  “event_dim” - the number of event dimensions.

<!-- -->

RESOLVAE.model[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1290-L1292)

<!-- -->

RESOLVAE.model_corrected[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1294-L1296)

<!-- -->

RESOLVAE.model_residuals[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1298-L1300)

<!-- -->

RESOLVAE.model_simplified[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1306-L1308)

<!-- -->

RESOLVAE.model_unconditioned[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/resolvi/_module.py#L1302-L1304)

<!-- -->

RESOLVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods
