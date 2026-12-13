# scvi.module.LDVAE

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.LDVAE.html

# scvi.module.LDVAE

class scvi.module.LDVAE(*n_input*, *n_batch=0*, *n_labels=0*, *n_hidden=128*, *n_latent=10*, *n_layers_encoder=1*, *dropout_rate=0.1*, *dispersion='gene'*, *log_variational=True*, *gene_likelihood='nb'*, *use_batch_norm=True*, *bias=False*, *latent_distribution='normal'*, *use_observed_lib_size=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vae.py#L752-L895)
Bases: [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module._vae.VAE")

Linear-decoded Variational auto-encoder model.

Implementation of \[[Svensson *et al.*, 2020](https://docs.scvi-tools.org/en/stable/references.html#id33 "Valentine Svensson, Adam Gayoso, Nir Yosef, and Lior Pachter. Interpretable factor models of single-cell RNA-seq via variational autoencoders. Bioinformatics, 36(11):3418–3421, March 2020. doi:10.1093/bioinformatics/btaa169.")\].

This model uses a linear decoder, directly mapping the latent representation to gene expression levels. It still uses a deep neural network to encode the latent representation.

Compared to standard VAE, this model is less powerful but can be used to inspect which genes contribute to variation in the dataset. It may also be used for all scVI tasks, like differential expression, batch correction, imputation, etc. However, batch correction may be less powerful as it assumes a linear model.

Parameters:
**n_input** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of labels

**n_hidden** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `128`)
Number of nodes per hidden layer (for encoder)

**n_latent** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimensionality of the latent space

**n_layers_encoder** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
Number of hidden layers used for encoder NNs

**dropout_rate** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Dropout rate for neural networks

**dispersion** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'gene'`)
One of the following

- `'gene'` - dispersion parameter of NB is constant per gene across cells

- `'gene-batch'` - dispersion can differ between different batches

- `'gene-label'` - dispersion can differ between different labels

- `'gene-cell'` - dispersion can differ for every gene in every cell

**log_variational** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Log(data+1) prior to encoding for numerical stability. Not normalization.

**gene_likelihood** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'nb'`)
One of

- `'nb'` - Negative binomial distribution

- `'zinb'` - Zero-inflated negative binomial distribution

- `'poisson'` - Poisson distribution

**use_batch_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Bool whether to use batch norm in decoder

**bias** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Bool whether to have bias term in linear decoder

**latent_distribution** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'normal'`)
One of

- `'normal'` - Isotropic normal

- `'ln'` - Logistic normal with normal params N(0, 1)

**use_observed_lib_size** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Use observed library size for RNA as scaling factor in mean of conditional distribution.

**\*\*kwargs**

## Attributes table

|                                                                        |     |
|------------------------------------------------------------------------|-----|
| [`training`](#scvi.module.LDVAE.training "scvi.module.LDVAE.training") |     |

## Methods table

|                                                                                      |                                                 |
|--------------------------------------------------------------------------------------|-------------------------------------------------|
| [`get_loadings`](#scvi.module.LDVAE.get_loadings "scvi.module.LDVAE.get_loadings")() | Extract per-gene weights in the linear decoder. |

## Attributes

LDVAE.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

LDVAE.get_loadings()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/_vae.py#L877-L895)
Extract per-gene weights in the linear decoder.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")
