# scvi.external.mrvi.MRVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.mrvi.MRVAE.html

# scvi.external.mrvi.MRVAE

class scvi.external.mrvi.MRVAE(*n_input*, *n_sample*, *n_batch*, *n_labels*, *n_latent=30*, *n_latent_u=10*, *encoder_n_hidden=128*, *encoder_n_layers=2*, *z_u_prior=True*, *z_u_prior_scale=0.0*, *u_prior_scale=0.0*, *u_prior_mixture=True*, *u_prior_mixture_k=20*, *learn_z_u_prior_scale=False*, *scale_observations=False*, *px_kwargs=None*, *qz_kwargs=None*, *qu_kwargs=None*, *n_obs_per_sample=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_module.py#L364-L713)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Multi-resolution Variational Inference (MrVI) module.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input features.

**n_sample** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of samples.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of batches.

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of labels.

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)
Number of latent variables for `z`.

**n_latent_u** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of latent variables for `u`.

**encoder_n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of hidden units in the encoder.

**encoder_n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of layers in the encoder.

**z_u_prior** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to place a Gaussian prior on `z` given `u`.

**z_u_prior_scale** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Natural log of the scale parameter of the Gaussian prior placed on `z` given `u`. Only applies of `learn_z_u_prior_scale` is `False`.

**u_prior_scale** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Natural log of the scale parameter of the Gaussian prior placed on `u`. If `u_prior_mixture` is `True`, this scale applies to each mixture component distribution.

**u_prior_mixture** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use a mixture of Gaussians prior for `u`.

**u_prior_mixture_k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)
Number of mixture components to use for the mixture of Gaussians prior on `u`.

**learn_z_u_prior_scale** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to learn the scale parameter of the prior distribution of `z` given `u`.

**scale_observations** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to scale the loss associated with each observation by the total number of observations linked to the associated sample.

**px_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments for the generative model.

**qz_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments for the inference model from `u` to `z`.

**qu_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments for the inference model from `x` to `u`.

**training**
Whether the model is in training mode.

**n_obs_per_sample** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of observations per sample.

## Attributes table

|                                                                                      |     |
|--------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.mrvi.MRVAE.training "scvi.external.mrvi.MRVAE.training") |     |

## Methods table

|                                                                                                                                                         |                                                                           |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| [`compute_h_from_x_eps`](#scvi.external.mrvi.MRVAE.compute_h_from_x_eps "scvi.external.mrvi.MRVAE.compute_h_from_x_eps")(x, sample_index, ...\[, ...\]) | Compute normalized gene expression from observations using predefined eps |
| [`generative`](#scvi.external.mrvi.MRVAE.generative "scvi.external.mrvi.MRVAE.generative")(z, library, batch_index, label_index)                        | Generative model.                                                         |
| [`inference`](#scvi.external.mrvi.MRVAE.inference "scvi.external.mrvi.MRVAE.inference")(x, sample_index\[, mc_samples, ...\])                           | Run the recognition model.                                                |
| [`loss`](#scvi.external.mrvi.MRVAE.loss "scvi.external.mrvi.MRVAE.loss")(tensors, inference_outputs, ...\[, ...\])                                      | Compute the loss function value.                                          |

## Attributes

MRVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

MRVAE.compute_h_from_x_eps(*x*, *sample_index*, *batch_index*, *extra_eps*, *cf_sample=None*, *mc_samples=10*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_module.py#L690-L713)
Compute normalized gene expression from observations using predefined eps

<!-- -->

MRVAE.generative(*z*, *library*, *batch_index*, *label_index*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_module.py#L613-L647)
Generative model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

MRVAE.inference(*x*, *sample_index*, *mc_samples=None*, *cf_sample=None*, *use_mean=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_module.py#L538-L595)
Run the recognition model.

In the case of variational inference, this function will perform steps related to computing variational distribution parameters. In a VAE, this will involve running data through encoder networks.

This function should return a dictionary with str keys and [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") values.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

MRVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_module.py#L649-L688)
Compute the loss function value.

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")
