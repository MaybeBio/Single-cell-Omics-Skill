# scvi.external.sysvi.SysVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.sysvi.SysVAE.html

# scvi.external.sysvi.SysVAE

class scvi.external.sysvi.SysVAE(*n_input*, *n_batch*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *embed_categorical_covariates=False*, *prior='vamp'*, *n_prior_components=5*, *trainable_priors=True*, *pseudoinput_data=None*, *n_latent=15*, *n_hidden=256*, *n_layers=2*, *dropout_rate=0.1*, *out_var_mode='feature'*, *encoder_decoder_kwargs=None*, *embedding_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L22-L527)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass"), [`EmbeddingModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html#scvi.module.base.EmbeddingModuleMixin "scvi.module.base._embedding_mixin.EmbeddingModuleMixin")

CVAE with optional VampPrior and latent cycle consistency loss.

Described in [Hrovatin et al. (2023)](https://doi.org/10.1101/2023.11.03.565463).

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input features.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of batches.

**n_continuous_cov** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of continuous covariates.

**n_cats_per_cov** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
A list of integers containing the number of categories for each categorical covariate.

**embed_categorical_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True` embeds categorical covariates and batches into continuously valued vectors instead of using one-hot encoding.

**prior** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'standard_normal'`, `'vamp'`\] (default: `'vamp'`)
Which prior distribution to use. \* `'standard_normal'`: Standard normal distribution. \* `'vamp'`: VampPrior.

**n_prior_components** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)
Number of prior components for VampPrior.

**trainable_priors** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Should prior components of VampPrior be trainable.

**pseudoinput_data** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Initialisation data for VampPrior. Should match input tensors structure.

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `15`)
Number of latent space dimensions.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `256`)
Number of hidden nodes per layer for encoder and decoder.

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of hidden layers for encoder and decoder.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for encoder and decoder.

**out_var_mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'sample_feature'`, `'feature'`\] (default: `'feature'`)
How variance is predicted in decoder, see `VarEncoder`. One of the following: \* `'sample_feature'` - learn variance per sample and feature. \* `'feature'` - learn variance per feature, constant across samples.

**encoder_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Additional kwargs passed to encoder and decoder. Both encoder and decoder use `EncoderDecoder`.

**embedding_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`Embedding`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html#scvi.nn.Embedding "scvi.nn.Embedding") if `embed_categorical_covariates` is set to `True`.

## Attributes table

|                                                                                          |     |
|------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.sysvi.SysVAE.training "scvi.external.sysvi.SysVAE.training") |     |

## Methods table

|                                                                                                                                                        |                                                                         |
|--------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| [`forward`](#scvi.external.sysvi.SysVAE.forward "scvi.external.sysvi.SysVAE.forward")(tensors\[, ...\])                                                | Forward pass through the network.                                       |
| [`generative`](#scvi.external.sysvi.SysVAE.generative "scvi.external.sysvi.SysVAE.generative")(z, batch_index\[, cont_covs, ...\])                     | Generative: latent representation & covariates -\> expression.          |
| [`inference`](#scvi.external.sysvi.SysVAE.inference "scvi.external.sysvi.SysVAE.inference")(x, batch_index\[, cont_covs, ...\])                        | Inference: expression & covariates -\> latent representation.           |
| [`latent_cycle_consistency`](#scvi.external.sysvi.SysVAE.latent_cycle_consistency "scvi.external.sysvi.SysVAE.latent_cycle_consistency")(qz, qz_cycle) | MSE loss between standardised inputs.                                   |
| [`loss`](#scvi.external.sysvi.SysVAE.loss "scvi.external.sysvi.SysVAE.loss")(tensors, inference_outputs, ...\[, ...\])                                 | Compute loss of forward pass.                                           |
| [`random_select_batch`](#scvi.external.sysvi.SysVAE.random_select_batch "scvi.external.sysvi.SysVAE.random_select_batch")(batch)                       | Randomly selects a new batch different from the real one for each cell. |
| [`sample`](#scvi.external.sysvi.SysVAE.sample "scvi.external.sysvi.SysVAE.sample")(\*args, \*\*kwargs)                                                 | Generate expression samples from posterior generative distribution.     |

## Attributes

SysVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

SysVAE.forward(*tensors*, *get_inference_input_kwargs=None*, *get_generative_input_kwargs=None*, *inference_kwargs=None*, *generative_kwargs=None*, *loss_kwargs=None*, *compute_loss=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L328-L391)
Forward pass through the network.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
tensors to pass through

**get_inference_input_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `_get_inference_input()`

**get_generative_input_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `_get_generative_input()`

**inference_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `inference()`

**generative_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `generative()`

**loss_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword args for `loss()`

**compute_loss** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to compute loss on forward pass. This adds another return value.

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\], [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]\] \| [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\], [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\], [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")\]

<!-- -->

SysVAE.generative(*z*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *cycle_batch=None*, *compute_original=True*, *compute_cycle=True*, *y=None*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L303-L326)
Generative: latent representation & covariates -\> expression.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

SysVAE.inference(*x*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L286-L301)
Inference: expression & covariates -\> latent representation.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]

<!-- -->

static SysVAE.latent_cycle_consistency(*qz*, *qz_cycle*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L485-L514)
MSE loss between standardised inputs.

MSE loss should be computed on standardized latent representations as else model can learn to cheat the MSE loss by setting the latent representations to smaller numbers. Standardizer is fitted on concatenation of both inputs.

Parameters:
**qz** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Posterior distribution from the inference pass.

**qz_cycle** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Posterior distribution from the cycle inference pass.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

SysVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *reconstruction_weight=1.0*, *z_distance_cycle_weight=2.0*, *compute_cycle=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L393-L458)
Compute loss of forward pass.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Input tensors.

**inference_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Outputs of normal and cycle inference pass.

**generative_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Outputs of the normal generative pass.

**kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Weight for KL loss.

**reconstruction_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Weight for reconstruction loss.

**z_distance_cycle_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `2.0`)
Weight for cycle loss.

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")

Returns:
Loss components: Cycle loss is added to extra metrics as `'cycle_loss'`.

<!-- -->

SysVAE.random_select_batch(*batch*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L460-L483)
Randomly selects a new batch different from the real one for each cell.

Parameters:
**batch** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Tensor containing the real batch index for each cell.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
torch.Tensor Tensor with newly assigned batch indices for each cell.

<!-- -->

SysVAE.sample(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/sysvi/_module.py#L516-L527)
Generate expression samples from posterior generative distribution.

Not implemented as the use of decoded expression is not recommended for SysVI.

Raises:
[**NotImplementedError**](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError "(in Python v3.15)") –
