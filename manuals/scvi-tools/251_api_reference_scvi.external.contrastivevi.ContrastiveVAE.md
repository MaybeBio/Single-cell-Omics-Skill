# scvi.external.contrastivevi.ContrastiveVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.contrastivevi.ContrastiveVAE.html

# scvi.external.contrastivevi.ContrastiveVAE

class scvi.external.contrastivevi.ContrastiveVAE(*n_input*, *n_batch=0*, *n_hidden=128*, *n_background_latent=10*, *n_salient_latent=10*, *n_layers=1*, *dropout_rate=0.1*, *use_observed_lib_size=True*, *library_log_means=None*, *library_log_vars=None*, *wasserstein_penalty=0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L17-L610)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Variational inference for contrastive analysis of RNA-seq data.

Implements the contrastiveVI model of \[[Weinberger *et al.*, 2023](https://docs.scvi-tools.org/en/stable/references.html#id35 "Ethan Weinberger, Chris Lin, and Su-In Lee. Isolating salient variations of interest in single-cell data with contrastivevi. Nature Methods, 20(9):1336–1345, August 2023. doi:10.1038/s41592-023-01955-3.")\].

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches. If 0, no batch effect correction is performed.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer.

**n_background_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the background latent space.

**n_salient_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the salient latent space.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers used for encoder and decoder NNs.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks.

**use_observed_lib_size** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Use observed library size for RNA as scaling factor in mean of conditional distribution.

**library_log_means** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
1 x n_batch array of means of the log library sizes. Parameterize prior on library size if not using observed library size.

**library_log_vars** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
1 x n_batch array of variances of the log library sizes. Parameterize prior on library size if not using observed library size.

**wasserstein_penalty** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0`)
Weight of the Wasserstein distance loss that further discourages shared variations from leaking into the salient latent space.

## Attributes table

|                                                                                                                          |     |
|--------------------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.contrastivevi.ContrastiveVAE.training "scvi.external.contrastivevi.ContrastiveVAE.training") |     |

## Methods table

|                                                                                                                                                                                         |                                                                              |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| [`generative`](#scvi.external.contrastivevi.ContrastiveVAE.generative "scvi.external.contrastivevi.ContrastiveVAE.generative")(background, target)                                      | Run the generative model.                                                    |
| [`inference`](#scvi.external.contrastivevi.ContrastiveVAE.inference "scvi.external.contrastivevi.ContrastiveVAE.inference")(background, target\[, n_samples\])                          | Run the recognition model.                                                   |
| [`latent_kl_divergence`](#scvi.external.contrastivevi.ContrastiveVAE.latent_kl_divergence "scvi.external.contrastivevi.ContrastiveVAE.latent_kl_divergence")(variational_mean, ...)     | Computes KL divergence between a variational posterior and prior Gaussian.   |
| [`library_kl_divergence`](#scvi.external.contrastivevi.ContrastiveVAE.library_kl_divergence "scvi.external.contrastivevi.ContrastiveVAE.library_kl_divergence")(batch_index, ...)       | Computes KL divergence between library size variational posterior and prior. |
| [`loss`](#scvi.external.contrastivevi.ContrastiveVAE.loss "scvi.external.contrastivevi.ContrastiveVAE.loss")(concat_tensors, inference_outputs, ...)                                    | Computes loss terms for contrastiveVI.                                       |
| [`reconstruction_loss`](#scvi.external.contrastivevi.ContrastiveVAE.reconstruction_loss "scvi.external.contrastivevi.ContrastiveVAE.reconstruction_loss")(x, px_rate, px_r, px_dropout) | Computes likelihood loss for zero-inflated negative binomial distribution.   |
| [`sample`](#scvi.external.contrastivevi.ContrastiveVAE.sample "scvi.external.contrastivevi.ContrastiveVAE.sample")()                                                                    | Generate samples from the learned model.                                     |

## Attributes

ContrastiveVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

ContrastiveVAE.generative(*background*, *target*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L346-L377)
Run the generative model.

This function should return the parameters associated with the likelihood of the data. This is typically written as \\p(x\|z)\\.

This function should return a dictionary with str keys and [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") values.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\]

<!-- -->

ContrastiveVAE.inference(*background*, *target*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L294-L321)
Run the recognition model.

In the case of variational inference, this function will perform steps related to computing variational distribution parameters. In a VAE, this will involve running data through encoder networks.

This function should return a dictionary with str keys and [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") values.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\]

<!-- -->

static ContrastiveVAE.latent_kl_divergence(*variational_mean*, *variational_var*, *prior_mean*, *prior_var*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L412-L441)
Computes KL divergence between a variational posterior and prior Gaussian.

Parameters:
**variational_mean** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of the variational posterior Gaussian.

**variational_var** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Variance of the variational posterior Gaussian.

**prior_mean** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of the prior Gaussian.

**prior_var** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Variance of the prior Gaussian.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
KL divergence for each data point. If number of latent samples == 1, the tensor has shape (batch_size, ). If number of latent samples \> 1, the tensor has shape (n_samples, batch_size).

<!-- -->

ContrastiveVAE.library_kl_divergence(*batch_index*, *variational_library_mean*, *variational_library_var*, *library*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L443-L483)
Computes KL divergence between library size variational posterior and prior.

Both the variational posterior and prior are Log-Normal.

Parameters:
**batch_index** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Batch indices for batch-specific library size mean and variance.

**variational_library_mean** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of variational Log-Normal.

**variational_library_var** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Variance of variational Log-Normal.

**library** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Sampled library size.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
KL divergence for each data point. If number of latent samples == 1, the tensor has shape (batch_size, ). If number of latent samples \> 1, the tensor has shape (n_samples, batch_size).

<!-- -->

ContrastiveVAE.loss(*concat_tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L521-L607)
Computes loss terms for contrastiveVI.

Parameters:
**concat_tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\]
Tuple of data mini-batch. The first element contains background data mini-batch. The second element contains target data mini-batch.

**inference_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\]
Dictionary of inference step outputs. The keys are “background” and “target” for the corresponding outputs.

**generative_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\]
Dictionary of generative step outputs. The keys are “background” and “target” for the corresponding outputs.

**kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Importance weight for KL divergence of background and salient latent variables, relative to KL divergence of library size.

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")

Returns:
An scvi.module.base.LossOutput instance that records the following:

loss
One-dimensional tensor for overall loss used for optimization.

reconstruction_loss
Reconstruction loss with shape (n_samples, batch_size) if number of latent samples \> 1, or (batch_size, ) if number of latent samples == 1.

kl_local
KL divergence term with shape (n_samples, batch_size) if number of latent samples \> 1, or (batch_size, ) if number of latent samples == 1.

<!-- -->

static ContrastiveVAE.reconstruction_loss(*x*, *px_rate*, *px_r*, *px_dropout*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L379-L410)
Computes likelihood loss for zero-inflated negative binomial distribution.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Input data.

**px_rate** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Mean of distribution.

**px_r** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Inverse dispersion.

**px_dropout** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Logits scale of zero inflation probability.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
Negative log likelihood (reconstruction loss) for each data point. If number of latent samples == 1, the tensor has shape (batch_size, ). If number of latent samples \> 1, the tensor has shape (n_samples, batch_size).

<!-- -->

ContrastiveVAE.sample()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/contrastivevi/_module.py#L609-L610)
Generate samples from the learned model.
