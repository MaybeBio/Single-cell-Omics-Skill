# scvi.module.VAEC

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAEC.html

# scvi.module.VAEC

class scvi.module.VAEC(*n_input*, *n_batch=0*, *n_labels=0*, *n_fine_labels=None*, *n_hidden=128*, *n_latent=5*, *n_layers=2*, *log_variational=True*, *ct_weight=None*, *dropout_rate=0.05*, *encode_covariates=False*, *extra_encoder_kwargs=None*, *extra_decoder_kwargs=None*, *prior='normal'*, *num_classes_mog=10*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vaec.py#L23-L382)
Bases: [`EmbeddingModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html#scvi.module.base.EmbeddingModuleMixin "scvi.module.base._embedding_mixin.EmbeddingModuleMixin"), [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Conditional Variational auto-encoder model.

This is an implementation of the CondSCVI model

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches. If `0`, no batch correction is performed.

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of labels

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)
Dimensionality of the latent space

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Number of hidden layers used for encoder and decoder NNs

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Log(data+1) prior to encoding for numerical stability. Not normalization.

**ct_weight** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Multiplicative weight for cell type specific latent space.

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.05`)
Dropout rate for the encoder and decoder neural network.

**encode_covariates** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, covariates are concatenated to gene expression prior to passing through the encoder(s). Else, only gene expression is used.

**extra_encoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder").

**extra_decoder_kwargs** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers").

## Attributes table

|                                                                      |     |
|----------------------------------------------------------------------|-----|
| [`training`](#scvi.module.VAEC.training "scvi.module.VAEC.training") |     |

## Methods table

|                                                                                                                 |                                                                          |
|-----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| [`classify`](#scvi.module.VAEC.classify "scvi.module.VAEC.classify")(z\[, label_index\])                        | Forward pass through the encoder and classifier.                         |
| [`generative`](#scvi.module.VAEC.generative "scvi.module.VAEC.generative")(z, library, y\[, batch_index, ...\]) | Runs the generative model.                                               |
| [`inference`](#scvi.module.VAEC.inference "scvi.module.VAEC.inference")(x, y\[, batch_index, n_samples\])       | High level inference method.                                             |
| [`loss`](#scvi.module.VAEC.loss "scvi.module.VAEC.loss")(tensors, inference_outputs, ...\[, ...\])              | Loss computation.                                                        |
| [`sample`](#scvi.module.VAEC.sample "scvi.module.VAEC.sample")(tensors\[, n_samples\])                          | Generate observation samples from the posterior predictive distribution. |

## Attributes

VAEC.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

VAEC.classify(*z*, *label_index=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vaec.py#L230-L253)
Forward pass through the encoder and classifier.

Parameters:
**z** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Tensor of shape `(n_obs, n_latent)`.

**label_index** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Tensor of shape `(n_obs,)` denoting label indices.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
Tensor of shape `(n_obs, n_labels)` denoting logit scores per label.

<!-- -->

VAEC.generative(*z*, *library*, *y*, *batch_index=None*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vaec.py#L255-L276)
Runs the generative model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

VAEC.inference(*x*, *y*, *batch_index=None*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vaec.py#L196-L228)
High level inference method.

Runs the inference (encoder) model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

VAEC.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *labelled_tensors=None*, *classification_ratio=5.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vaec.py#L278-L342)
Loss computation.

<!-- -->

VAEC.sample(*tensors*, *n_samples=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vaec.py#L344-L382)
Generate observation samples from the posterior predictive distribution.

The posterior predictive distribution is written as \\p(\hat{x} \mid x)\\.

Parameters:
**tensors** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]
Tensors dict

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of required samples for each cell

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

Returns:
x_new : [`torch.Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") tensor with shape (n_cells, n_genes, n_samples)
