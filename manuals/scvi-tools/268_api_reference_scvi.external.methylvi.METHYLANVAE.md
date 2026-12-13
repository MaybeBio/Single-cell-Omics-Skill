# scvi.external.methylvi.METHYLANVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.METHYLANVAE.html

# scvi.external.methylvi.METHYLANVAE

class scvi.external.methylvi.METHYLANVAE(*n_input*, *contexts*, *num_features_per_context*, *n_batch=0*, *n_cats_per_cov=None*, *n_labels=0*, *n_hidden=128*, *n_latent=10*, *n_layers=1*, *dropout_rate=0.1*, *likelihood='betabinomial'*, *dispersion='region'*, *y_prior=None*, *labels_groups=None*, *linear_classifier=False*, *classifier_parameters=None*, *use_batch_norm='both'*, *use_layer_norm='none'*, *\*\*model_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylanvi_module.py#L21-L270)
Bases: [`SupervisedModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html#scvi.module.base.SupervisedModuleClass "scvi.module.base._base_module.SupervisedModuleClass"), [`METHYLVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.METHYLVAE.html#scvi.external.methylvi.METHYLVAE "scvi.external.methylvi._methylvi_module.METHYLVAE"), [`BSSeqModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.BSSeqModuleMixin.html#scvi.external.methylvi.BSSeqModuleMixin "scvi.external.methylvi._base_components.BSSeqModuleMixin")

Methylation annotation using variational inference.

This is an implementation of the MethylANVI model described in \[[Weinberger and Lee, 2023](https://docs.scvi-tools.org/en/stable/references.html#id36 "Ethan Weinberger and Su-In Lee. A deep generative model of single-cell methylomic data. In NeurIPS 2023 Generative AI and Biology (GenBio) Workshop. 2023. URL: https://openreview.net/forum?id=Mg2DM0F3AY.")\].

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of labels

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the latent space

**n_layers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers used for encoder and decoder NNs

**n_continuous_cov**
Number of continuous covarites

**n_cats_per_cov** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of categories for each extra categorical covariate

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks

**likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'betabinomial'`, `'binomial'`\] (default: `'betabinomial'`)
One of \* `'betabinomial'` - BetaBinomial distribution \* `'binomial'` - Binomial distribution

**dispersion** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'region'`, `'region-cell'`\] (default: `'region'`)
One of the following \* `'region'` - dispersion parameter of BetaBinomial is constant per region across cells \* `'region-cell'` - dispersion can differ for every region in every cell

**y_prior** default: `None`
If None, initialized to uniform probability over cell types

**labels_groups** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `None`)
Label group designations

**linear_classifier** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, uses a single linear layer for classification instead of a multi-layer perceptron.

**classifier_parameters** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Keyword arguments passed into [`Classifier`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.Classifier.html#scvi.module.Classifier "scvi.module.Classifier").

**use_batch_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'both'`)
Whether to use batch norm in layers

**use_layer_norm** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'encoder'`, `'decoder'`, `'none'`, `'both'`\] (default: `'none'`)
Whether to use layer norm in layers

**\*\*model_kwargs**
Keyword args for [`METHYLVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.methylvi.METHYLVAE.html#scvi.external.methylvi.METHYLVAE "scvi.external.methylvi.METHYLVAE")

## Attributes table

|                                                                                                          |     |
|----------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.methylvi.METHYLANVAE.training "scvi.external.methylvi.METHYLANVAE.training") |     |

## Methods table

|                                                                                                                                                    |                                                                |
|----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| [`classify`](#scvi.external.methylvi.METHYLANVAE.classify "scvi.external.methylvi.METHYLANVAE.classify")(mc, cov\[, batch_index, cont_covs, ...\]) | Forward pass through the encoder and classifier of methylANVI. |
| [`loss`](#scvi.external.methylvi.METHYLANVAE.loss "scvi.external.methylvi.METHYLANVAE.loss")(tensors, inference_outputs, ...\[, ...\])             | Compute the loss.                                              |

## Attributes

METHYLANVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

METHYLANVAE.classify(*mc*, *cov*, *batch_index=None*, *cont_covs=None*, *cat_covs=None*, *use_posterior_mean=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylanvi_module.py#L158-L177)
Forward pass through the encoder and classifier of methylANVI.

Return type:
[`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")

<!-- -->

METHYLANVAE.loss(*tensors*, *inference_outputs*, *generative_outputs*, *feed_labels=False*, *kl_weight=1*, *labelled_tensors=None*, *classification_ratio=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/methylvi/_methylanvi_module.py#L179-L270)
Compute the loss.
