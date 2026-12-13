# scvi.external.drvi.DRVIModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.DRVIModule.html

# scvi.external.drvi.DRVIModule

class scvi.external.drvi.DRVIModule(*n_input*, *n_split_latent=None*, *split_method='split_map'*, *n_split_output='auto'*, *split_aggregation='logsumexp'*, *decoder_reuse_weights='everywhere'*, *n_latent=128*, *n_hidden=256*, *n_layers=1*, *dropout_rate=0.1*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *dispersion='gene'*, *gene_likelihood='pnb'*, *deeply_inject_covariates=False*, *use_batch_norm='none'*, *use_layer_norm='both'*, *activation_fn='elu'*, *mean_activation=None*, *residual=False*, *extra_encoder_kwargs=None*, *extra_decoder_kwargs=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_module.py#L68-L343)
Bases: [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module._vae.VAE")

PyTorch module for DRVI: a disentangled-representation VAE with an additive split decoder.

Subclasses [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE"), reusing its encoder, inference, loss (reconstruction + `KL(qz || N(0, I))`) and likelihoods unchanged. The only deviation is the decoder: the latent is split into `n_split_latent` groups that are decoded independently and aggregated, which is what gives DRVI its interpretable latent factors. See [`DecoderDRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.DecoderDRVI.html#scvi.external.drvi.DecoderDRVI "scvi.external.drvi.DecoderDRVI").

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes.

**n_split_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of latent splits. `None` or `-1` splits every latent dimension (`n_latent`), which is the default disentangled setting.

**split_method** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'split_mask'`, `'split_map'`\] (default: `'split_map'`)
Latent-to-split mapping, one of `"split_mask"` or `"split_map"`. See [`DecoderDRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.DecoderDRVI.html#scvi.external.drvi.DecoderDRVI "scvi.external.drvi.DecoderDRVI").

**n_split_output** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`\] (default: `'auto'`)
Per-split projection output width, i.e. the input dimension to each split’s decoder body. `"auto"` (default) uses `n_latent`. For `"split_map"` this is the learned per-split projection size; for `"split_mask"` it must equal `n_latent`. See [`DecoderDRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.DecoderDRVI.html#scvi.external.drvi.DecoderDRVI "scvi.external.drvi.DecoderDRVI").

**split_aggregation** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'mean'`, `'logsumexp'`\] (default: `'logsumexp'`)
Per-split aggregation, one of `"mean"` or `"logsumexp"`. See [`DecoderDRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.DecoderDRVI.html#scvi.external.drvi.DecoderDRVI "scvi.external.drvi.DecoderDRVI").

**decoder_reuse_weights** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'everywhere'`, `'last'`, `'hidden'`, `'nowhere'`, `'hidden_except_first'`\] (default: `'everywhere'`)
Decoder weight-sharing policy across splits, one of `"everywhere"` (default), `"hidden"`, `"last"`, `"hidden_except_first"` or `"nowhere"`. See [`DecoderDRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.DecoderDRVI.html#scvi.external.drvi.DecoderDRVI "scvi.external.drvi.DecoderDRVI").

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Dimensionality of the latent space.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for the **encoder** hidden layers. The decoder uses no dropout.

**gene_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'nb'`, `'pnb'`, `'zinb'`, `'poisson'`, `'normal'`, `'normal_unit_var'`\] (default: `'pnb'`)
Reconstruction likelihood. One of:

- `"nb"` (default) - negative binomial (mean `= library * softmax(decoder)`).

- `"pnb"` - parametrized negative binomial: same mean, but modeled in **log space** via [`LogNegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.LogNegativeBinomial.html#scvi.external.drvi.LogNegativeBinomial "scvi.external.drvi.LogNegativeBinomial"). This is the numerically stable, additive form that composes the per-split log contributions of the decoder (recommended with `split_aggregation="logsumexp"`).

- `"zinb"` - zero-inflated negative binomial.

- `"poisson"` - Poisson.

- `"normal"` - Gaussian with the mean modeled directly (no library/softmax) and per-gene variance modeled in log space; use with continuous (e.g. log-normalized) data.

- `"normal_unit_var"` - Gaussian with unit variance.

**activation_fn** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] (default: `'elu'`)
Hidden-layer activation for both the encoder and the split decoder. Either a name (one of `"elu"` (default, DRVI’s choice),\`\`”relu”``` , or an ``nn.Module ``` subclass.

**mean_activation** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))")\] \| [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Activation applied to the encoder’s latent mean `q_m`. `None` (default) is a no-op; a non-identity activation (e.g. `"ReLU"`) constrains the latent space (e.g. non-negative means). Accepts the name of a [`torch.nn`](https://docs.pytorch.org/docs/master/nn.html#module-torch.nn "(in PyTorch main (2.13.0a0+git7e49a76 ))") class with an optional positional argument after an underscore (e.g. `"ReLU"`, `"GELU"`, `"ELU_0.5"`, `"LeakyReLU_0.2"`), an `nn.Module` subclass, or an instance. Applied only to the latent encoder, not the library encoder.

**residual** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Add residual skip connections around the same-width hidden blocks of the encoder body and the decoder split body (the [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers") `residual` flag). Requires `n_layers >= 2` to have any effect.

**extra_encoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments for the encoder [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers").

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments for the decoder [`SplitFCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.drvi.SplitFCLayers.html#scvi.external.drvi.SplitFCLayers "scvi.external.drvi.SplitFCLayers").

**\*\*kwargs**
Additional keyword arguments for [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE").

## Attributes table

|                                                                                                |     |
|------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.drvi.DRVIModule.training "scvi.external.drvi.DRVIModule.training") |     |

## Methods table

|                                                                                                                                        |                                                      |
|----------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| [`generative`](#scvi.external.drvi.DRVIModule.generative "scvi.external.drvi.DRVIModule.generative")(z, library, batch_index\[, ...\]) | Run the generative process via the additive decoder. |

## Attributes

DRVIModule.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

DRVIModule.generative(*z*, *library*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *size_factor=None*, *y=None*, *transform_batch=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/drvi/_module.py#L269-L343)
Run the generative process via the additive decoder.

Mirrors [`scvi.module.VAE.generative()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE.generative "scvi.module.VAE.generative") but passes continuous covariates to the decoder separately (so the split transformation only sees the latent dimensions). With the embedding batch representation, the learned batch embedding is injected into each split as an extra continuous covariate. Any extra `**kwargs` are handed to the decoder.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\]
