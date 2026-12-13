# scvi.module.AutoZIVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.AutoZIVAE.html

# scvi.module.AutoZIVAE

class scvi.module.AutoZIVAE(*n_input*, *alpha_prior=0.5*, *beta_prior=0.5*, *minimal_dropout=0.01*, *zero_inflation='gene'*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L20-L413)
Bases: [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module._vae.VAE")

Implementation of the AutoZI model \[[Clivio *et al.*, 2019](https://docs.scvi-tools.org/en/stable/references.html#id18 "Oscar Clivio, Romain Lopez, Jeffrey Regier, Adam Gayoso, Michael I. Jordan, and Nir Yosef. Detecting zero-inflated genes in single-cell transcriptomics data. Machine Learning in Computational Biology, October 2019. doi:10.1101/794875.")\].

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**alpha_prior** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0.5`)
Float denoting the alpha parameter of the prior Beta distribution of the zero-inflation Bernoulli parameter. Should be between 0 and 1, not included. When set to `None`, will be set to 1 - beta_prior if beta_prior is not `None`, otherwise the prior Beta distribution will be learned on an Empirical Bayes fashion.

**beta_prior** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0.5`)
Float denoting the beta parameter of the prior Beta distribution of the zero-inflation Bernoulli parameter. Should be between 0 and 1, not included. When set to `None`, will be set to 1 - alpha_prior if alpha_prior is not `None`, otherwise the prior Beta distribution will be learned on an Empirical Bayes fashion.

**minimal_dropout** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.01`)
Float denoting the lower bound of the cell-gene ZI rate in the ZINB component. Must be non-negative. Can be set to 0 but not recommended as this may make the mixture problem ill-defined.

**zero_inflation** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gene'`, `'gene-batch'`, `'gene-label'`, `'gene-cell'`\] (default: `'gene'`)
One of the following:

- `'gene'` - zero-inflation Bernoulli parameter of AutoZI is constant per gene across cells

- `'gene-batch'` - zero-inflation Bernoulli parameter can differ between different batches

- `'gene-label'` - zero-inflation Bernoulli parameter can differ between different labels

- `'gene-cell'` - zero-inflation Bernoulli parameter can differ for every gene in every cell

See VAE docstring (scvi/models/vae.py) for more parameters. `reconstruction_loss` should not be specified.

Examples

    >>> gene_dataset = CortexDataset()
    >>> autozivae = AutoZIVAE(
            gene_dataset.nb_genes, alpha_prior=0.5, beta_prior=0.5, minimal_dropout=0.01
        )

## Attributes table

|                                                                                |     |
|--------------------------------------------------------------------------------|-----|
| [`training`](#scvi.module.AutoZIVAE.training "scvi.module.AutoZIVAE.training") |     |

## Methods table

|                                                                                                                                                                     |                                                                             |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| [`compute_global_kl_divergence`](#scvi.module.AutoZIVAE.compute_global_kl_divergence "scvi.module.AutoZIVAE.compute_global_kl_divergence")()                        | Compute global KL divergence.                                               |
| [`generative`](#scvi.module.AutoZIVAE.generative "scvi.module.AutoZIVAE.generative")(z, library\[, batch_index, y, ...\])                                           | Run the generative model.                                                   |
| [`get_alphas_betas`](#scvi.module.AutoZIVAE.get_alphas_betas "scvi.module.AutoZIVAE.get_alphas_betas")(\[as_numpy\])                                                | Get the parameters of the Bernoulli beta prior and posterior distributions. |
| [`get_reconstruction_loss`](#scvi.module.AutoZIVAE.get_reconstruction_loss "scvi.module.AutoZIVAE.get_reconstruction_loss")(x, px_rate, px_r, ...)                  | Compute the reconstruction loss.                                            |
| [`loss`](#scvi.module.AutoZIVAE.loss "scvi.module.AutoZIVAE.loss")(tensors, inference_outputs, ...\[, ...\])                                                        | Compute the loss.                                                           |
| [`rescale_dropout`](#scvi.module.AutoZIVAE.rescale_dropout "scvi.module.AutoZIVAE.rescale_dropout")(px_dropout\[, eps_log\])                                        | Rescale dropout rate.                                                       |
| [`reshape_bernoulli`](#scvi.module.AutoZIVAE.reshape_bernoulli "scvi.module.AutoZIVAE.reshape_bernoulli")(bernoulli_params\[, ...\])                                | Reshape Bernoulli parameters to match the input tensor.                     |
| [`sample_bernoulli_params`](#scvi.module.AutoZIVAE.sample_bernoulli_params "scvi.module.AutoZIVAE.sample_bernoulli_params")(\[batch_index, y, ...\])                | Sample Bernoulli parameters from the posterior distribution.                |
| [`sample_from_beta_distribution`](#scvi.module.AutoZIVAE.sample_from_beta_distribution "scvi.module.AutoZIVAE.sample_from_beta_distribution")(alpha, beta\[, ...\]) | Sample from a beta distribution.                                            |

## Attributes

AutoZIVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

AutoZIVAE.compute_global_kl_divergence()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L317-L325)
Compute global KL divergence.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

AutoZIVAE.generative(*z*, *library*, *batch_index=None*, *y=None*, *size_factor=None*, *cont_covs=None*, *cat_covs=None*, *n_samples=1*, *eps_log=1e-08*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L278-L315)
Run the generative model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

AutoZIVAE.get_alphas_betas(*as_numpy=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L146-L161)
Get the parameters of the Bernoulli beta prior and posterior distributions.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]

<!-- -->

AutoZIVAE.get_reconstruction_loss(*x*, *px_rate*, *px_r*, *px_dropout*, *bernoulli_params*, *eps_log=1e-08*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L327-L351)
Compute the reconstruction loss.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

AutoZIVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *n_obs=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L353-L413)
Compute the loss.

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

AutoZIVAE.rescale_dropout(*px_dropout*, *eps_log=1e-08*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L265-L276)
Rescale dropout rate.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

AutoZIVAE.reshape_bernoulli(*bernoulli_params*, *batch_index=None*, *y=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L199-L231)
Reshape Bernoulli parameters to match the input tensor.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

AutoZIVAE.sample_bernoulli_params(*batch_index=None*, *y=None*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L233-L263)
Sample Bernoulli parameters from the posterior distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

AutoZIVAE.sample_from_beta_distribution(*alpha*, *beta*, *eps_gamma=1e-30*, *eps_sample=1e-07*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_autozivae.py#L163-L197)
Sample from a beta distribution.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
