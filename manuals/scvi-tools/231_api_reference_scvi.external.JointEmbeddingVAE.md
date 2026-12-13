# scvi.external.JointEmbeddingVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.JointEmbeddingVAE.html

# scvi.external.JointEmbeddingVAE

class scvi.external.JointEmbeddingVAE(*n_input*, *\*args*, *joint_embedding_weight=100.0*, *lambda_off_diag=0.01*, *min_library_size=10.0*, *reconstruction_weight=1.0*, *variance_weight=0.0*, *use_joint_embedding=True*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/joint_embedding_scvi/_module.py#L24-L222)
Bases: [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module._vae.VAE")

VAE with joint embedding loss using binomial thinning and CCO \[[Svensson, 2026](https://docs.scvi-tools.org/en/stable/references.html#id46 "Valentine Svensson. Improving scvi for low-count cells through self-supervised augmentation. bioRxiv, 2026. doi:10.64898/2026.02.11.705441.")\].

This module extends the standard VAE with a cross-correlation objective (CCO) loss that encourages the embedding of a thinned view to match the embedding of the original data. This promotes robustness to count dropout/noise.

Thinning probabilities are dynamically sampled per cell to produce target library sizes that are log-uniform between min_library_size and the observed library size. This matches realistic library size variation in single-cell data.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input features.

**joint_embedding_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `100.0`)
Weight for the CCO loss. Default is 100.0.

**lambda_off_diag** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.01`)
Off-diagonal penalty in CCO loss. Default is 0.01.

**min_library_size** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `10.0`)
Minimum target library size for thinning. Default is 10. Thinned library sizes are sampled log-uniformly between this value and the observed library size.

**reconstruction_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Weight for reconstruction loss. Default is 1.0. Set to 0.0 for pure self-supervised training with only CCO loss.

**variance_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Weight for variance regularization loss (VICReg-style). Default is 0.0. Set to positive value (e.g., 1.0) to prevent dimension collapse in self-supervised training.

**use_joint_embedding** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to use joint embedding loss. Default is True. Set to False to train as standard SCVI.

**\*\*kwargs**
Additional keyword arguments passed to [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE").

See also

[`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE")

## Attributes table

|                                                                                                    |     |
|----------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.JointEmbeddingVAE.training "scvi.external.JointEmbeddingVAE.training") |     |

## Methods table

|                                                                                                                                  |                                                               |
|----------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| [`loss`](#scvi.external.JointEmbeddingVAE.loss "scvi.external.JointEmbeddingVAE.loss")(tensors, inference_outputs, ...\[, ...\]) | Compute the loss including optional joint embedding CCO loss. |

## Attributes

JointEmbeddingVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

JointEmbeddingVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *joint_embedding_weight=None*, *reconstruction_weight=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/joint_embedding_scvi/_module.py#L96-L222)
Compute the loss including optional joint embedding CCO loss.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Dictionary of input tensors.

**inference_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]
Dictionary of inference outputs.

**generative_outputs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]
Dictionary of generative outputs.

**kl_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)
Weight for KL divergence term.

**joint_embedding_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Optional override for joint embedding weight.

**reconstruction_weight** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Optional override for reconstruction weight. Set to 0.0 for pure self-supervised training.

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")

Returns:
LossOutput Loss output with total loss, reconstruction loss, KL terms, and CCO loss in extra_metrics.
