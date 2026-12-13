# scvi.external.decipher.DecipherPyroModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.decipher.DecipherPyroModule.html

# scvi.external.decipher.DecipherPyroModule

class scvi.external.decipher.DecipherPyroModule(*dim_genes*, *dim_v=2*, *dim_z=10*, *layers_v_to_z=(64,)*, *layers_z_to_x=()*, *beta=0.1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_module.py#L20-L182)
Bases: [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base._base_module.PyroBaseModuleClass")

Pyro Module for the Decipher model.

This module implements the Decipher model for dimensionality reduction and interpretable representation learning in single-cell RNA sequencing data.

Parameters:
**dim_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of genes (features) in the dataset.

**dim_v** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)
Dimension of the interpretable latent space v.

**dim_z** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Dimension of the intermediate latent space z.

**layers_v_to_z** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `(64,)`)
Hidden layer sizes for the v to z decoder network.

**layers_z_to_x** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `()`)
Hidden layer sizes for the z to x decoder network.

**beta** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Regularization parameter for the KL divergence.

## Attributes table

|                                                                                                                        |     |
|------------------------------------------------------------------------------------------------------------------------|-----|
| [`device`](#scvi.external.decipher.DecipherPyroModule.device "scvi.external.decipher.DecipherPyroModule.device")       |     |
| [`training`](#scvi.external.decipher.DecipherPyroModule.training "scvi.external.decipher.DecipherPyroModule.training") |     |

## Methods table

|                                                                                                                                                                                             |                                                                |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| [`guide`](#scvi.external.decipher.DecipherPyroModule.guide "scvi.external.decipher.DecipherPyroModule.guide")(x\[, beta\])                                                                  |                                                                |
| [`model`](#scvi.external.decipher.DecipherPyroModule.model "scvi.external.decipher.DecipherPyroModule.model")(x\[, beta\])                                                                  |                                                                |
| [`predictive_log_likelihood`](#scvi.external.decipher.DecipherPyroModule.predictive_log_likelihood "scvi.external.decipher.DecipherPyroModule.predictive_log_likelihood")(x\[, n_samples\]) | Calculate the predictive log-likelihood for a Decipher module. |

## Attributes

DecipherPyroModule.device[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_module.py#L77-L79)

<!-- -->

DecipherPyroModule.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

DecipherPyroModule.guide(*x*, *beta=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_module.py#L129-L149)

<!-- -->

DecipherPyroModule.model(*x*, *beta=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_module.py#L86-L127)

<!-- -->

DecipherPyroModule.predictive_log_likelihood(*x*, *n_samples=5*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/_module.py#L151-L182)
Calculate the predictive log-likelihood for a Decipher module.

This function performs multiple runs through the dataloader to obtain an empirical estimate of the predictive log-likelihood. It calculates the log-likelihood for each run and returns the average. The beta parameter of the Decipher module is temporarily modified and restored even if an exception occurs. Used by default as an early stopping criterion.

Parameters:
**x** [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")
Batch of data to compute the log-likelihood for.

**n_samples** int, optional (default: `5`)
Number of passes through the dataloader (default is 5).

Returns:
float The average estimated predictive log-likelihood across multiple runs.
