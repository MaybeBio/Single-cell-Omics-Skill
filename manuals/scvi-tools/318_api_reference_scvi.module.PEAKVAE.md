# scvi.module.PEAKVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.PEAKVAE.html

# scvi.module.PEAKVAE

class scvi.module.PEAKVAE(*n_input_regions*, *n_batch=0*, *n_hidden=None*, *n_latent=None*, *n_layers_encoder=2*, *n_layers_decoder=2*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *dropout_rate=0.1*, *model_depth=True*, *region_factors=True*, *use_batch_norm='none'*, *use_layer_norm='both'*, *latent_distribution='normal'*, *deeply_inject_covariates=False*, *encode_covariates=False*, *extra_encoder_kwargs=None*, *extra_decoder_kwargs=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_peakvae.py#L80-L348)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Variational auto-encoder model for ATAC-seq data.

This is an implementation of the peakVI model described in.

Parameters:
**n_input_regions** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input regions.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches, if 0, no batch correction is performed.

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
Number of nodes per hidden layer. If `None`, defaults to the square root of the number of regions.

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `None`)
Dimensionality of the latent space. If `None`, defaults to the square root of `n_hidden`.

**n_layers_encoder** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of hidden layers used for encoder NN.

**n_layers_decoder** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of hidden layers used for decoder NN.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks

**model_depth** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Model library size factors or not.

**region_factors** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Include region-specific factors in the model

**use_batch_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'none'`)
One of the following

- `'encoder'` - use batch normalization in the encoder only

- `'decoder'` - use batch normalization in the decoder only

- `'none'` - do not use batch normalization (default)

- `'both'` - use batch normalization in both the encoder and decoder

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
One of the following

- `'encoder'` - use layer normalization in the encoder only

- `'decoder'` - use layer normalization in the decoder only

- `'none'` - do not use layer normalization

- `'both'` - use layer normalization in both the encoder and decoder (default)

**latent_distribution** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'normal'`, `'ln'`\] (default: `'normal'`)
which latent distribution to use, options are

- `'normal'` - Normal distribution (default)

- `'ln'` - Logistic normal distribution (Normal(0, I) transformed by softmax)

**deeply_inject_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to deeply inject covariates into all layers of the decoder. If False (default), covariates will only be included in the input layer.

**encode_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to concatenate covariates to expression in encoder.

**extra_encoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments passed into [`scvi.nn.Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder").

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Extra keyword arguments passed into [`scvi.nn.Decoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Decoder.html#scvi.nn.Decoder "scvi.nn.Decoder").

## Attributes table

|                                                                            |     |
|----------------------------------------------------------------------------|-----|
| [`training`](#scvi.module.PEAKVAE.training "scvi.module.PEAKVAE.training") |     |

## Methods table

|                                                                                                                                     |                                       |
|-------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| [`generative`](#scvi.module.PEAKVAE.generative "scvi.module.PEAKVAE.generative")(z, qz_m, batch_index\[, ...\])                     | Runs the generative model.            |
| [`get_reconstruction_loss`](#scvi.module.PEAKVAE.get_reconstruction_loss "scvi.module.PEAKVAE.get_reconstruction_loss")(p, d, f, x) | Compute the reconstruction loss.      |
| [`inference`](#scvi.module.PEAKVAE.inference "scvi.module.PEAKVAE.inference")(x, batch_index, cont_covs, cat_covs)                  | Helper function used in forward pass. |
| [`loss`](#scvi.module.PEAKVAE.loss "scvi.module.PEAKVAE.loss")(tensors, inference_outputs, ...\[, ...\])                            | Compute the loss.                     |

## Attributes

PEAKVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

PEAKVAE.generative(*z*, *qz_m*, *batch_index*, *cont_covs=None*, *cat_covs=None*, *use_z_mean=False*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_peakvae.py#L297-L329)
Runs the generative model.

<!-- -->

PEAKVAE.get_reconstruction_loss(*p*, *d*, *f*, *x*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_peakvae.py#L258-L261)
Compute the reconstruction loss.

<!-- -->

PEAKVAE.inference(*x*, *batch_index*, *cont_covs*, *cat_covs*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_peakvae.py#L263-L295)
Helper function used in forward pass.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

PEAKVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_peakvae.py#L331-L348)
Compute the loss.
