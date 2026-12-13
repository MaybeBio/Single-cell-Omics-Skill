# scvi.external.cellassign.CellAssignModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.cellassign.CellAssignModule.html

# scvi.external.cellassign.CellAssignModule

class scvi.external.cellassign.CellAssignModule(*n_genes*, *rho*, *basis_means*, *b_g_0=None*, *random_b_g_0=True*, *n_batch=0*, *n_cats_per_cov=None*, *n_continuous_cov=0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cellassign/_module.py#L17-L264)
Bases: [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module._vae.VAE")

Model for CellAssign.

Parameters:
**n_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**n_labels**
Number of input cell types

**rho** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Binary matrix of cell type markers

**basis_means** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Basis means numpy array

**b_g_0** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Base gene expression tensor. If `None`, use randomly initialized `b_g_0`.

**random_b_g_0** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Override to enforce randomly initialized `b_g_0`. If `True`, use random default if `False` defaults to `b_g_0`.

**n_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of batches, if 0, no batch correction is performed.

**n_cats_per_cov** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Number of categories for each extra categorical covariate

**n_continuous_cov** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Number of continuous covariates

## Attributes table

|                                                                                                                        |     |
|------------------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.cellassign.CellAssignModule.training "scvi.external.cellassign.CellAssignModule.training") |     |

## Methods table

|                                                                                                                                                                    |                                         |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| [`generative`](#scvi.external.cellassign.CellAssignModule.generative "scvi.external.cellassign.CellAssignModule.generative")(x, size_factor, batch_index\[, ...\]) | Run the generative model.               |
| [`loss`](#scvi.external.cellassign.CellAssignModule.loss "scvi.external.cellassign.CellAssignModule.loss")(tensors, inference_outputs, ...\[, n_obs\])             | Compute the loss.                       |
| [`sample`](#scvi.external.cellassign.CellAssignModule.sample "scvi.external.cellassign.CellAssignModule.sample")(tensors\[, n_samples, library_size\])             | Sample from the posterior distribution. |

## Attributes

CellAssignModule.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

CellAssignModule.generative(*x*, *size_factor*, *batch_index*, *design_matrix=None*, *transform_batch=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cellassign/_module.py#L139-L217)
Run the generative model.

<!-- -->

CellAssignModule.loss(*tensors*, *inference_outputs*, *generative_outputs*, *n_obs=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cellassign/_module.py#L219-L254)
Compute the loss.

<!-- -->

CellAssignModule.sample(*tensors*, *n_samples=1*, *library_size=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/cellassign/_module.py#L256-L264)
Sample from the posterior distribution.
