# scvi.module.SCANVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.SCANVAE.html

# scvi.module.SCANVAE

class scvi.module.SCANVAE(*n_input*, *n_batch=0*, *n_labels=0*, *n_hidden=128*, *n_latent=10*, *n_layers=1*, *n_continuous_cov=0*, *n_cats_per_cov=None*, *dropout_rate=0.1*, *dispersion='gene'*, *log_variational=True*, *gene_likelihood='zinb'*, *use_observed_lib_size=True*, *y_prior=None*, *labels_groups=None*, *linear_classifier=False*, *classifier_parameters=None*, *use_batch_norm='both'*, *use_layer_norm='none'*, *\*\*vae_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_scanvae.py#L26-L280)
Bases: [`SupervisedModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html#scvi.module.base.SupervisedModuleClass "scvi.module.base._base_module.SupervisedModuleClass"), [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module._vae.VAE")

Single-cell annotation using variational inference.

This is an implementation of the scANVI model described in \[[Xu *et al.*, 2021](https://docs.scvi-tools.org/en/stable/references.html#id37 "Chenling Xu, Romain Lopez, Edouard Mehlman, Jeffrey Regier, Michael I. Jordan, and Nir Yosef. Probabilistic harmonization and annotation of single-cell transcriptomics data with deep generative models. Molecular Systems Biology, January 2021. doi:10.15252/msb.20209620.")\], inspired from M1 + M2 model, as described in (<https://arxiv.org/pdf/1406.5298.pdf>).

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

**n_continuous_cov** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of continuous covarites

**n_cats_per_cov** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of categories for each extra categorical covariate

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks

**dispersion** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gene'`, `'gene-batch'`, `'gene-label'`, `'gene-cell'`\] (default: `'gene'`)
One of the following

- `'gene'` - dispersion parameter of NB is constant per gene across cells

- `'gene-batch'` - dispersion can differ between different batches

- `'gene-label'` - dispersion can differ between different labels

- `'gene-cell'` - dispersion can differ for every gene in every cell

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Log(data+1) prior to encoding for numerical stability. Not normalization.

**gene_likelihood** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'zinb'`, `'nb'`\] (default: `'zinb'`)
One of:

- `'nb'` - Negative binomial distribution

- `'zinb'` - Zero-inflated negative binomial distribution

**use_observed_lib_size** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If `True`, use the observed library size for RNA as the scaling factor in the mean of the conditional distribution.

**y_prior** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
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

**\*\*vae_kwargs**
Keyword args for [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE")

## Attributes table

|                                                                            |     |
|----------------------------------------------------------------------------|-----|
| [`training`](#scvi.module.SCANVAE.training "scvi.module.SCANVAE.training") |     |

## Methods table

|                                                                                                          |                   |
|----------------------------------------------------------------------------------------------------------|-------------------|
| [`loss`](#scvi.module.SCANVAE.loss "scvi.module.SCANVAE.loss")(tensors, inference_outputs, ...\[, ...\]) | Compute the loss. |

## Attributes

SCANVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

SCANVAE.loss(*tensors*, *inference_outputs*, *generative_ouputs*, *kl_weight=1.0*, *labelled_tensors=None*, *classification_ratio=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_scanvae.py#L178-L280)
Compute the loss.
