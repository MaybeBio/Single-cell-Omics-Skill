# scvi.external.stereoscope.SpatialDeconv

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.stereoscope.SpatialDeconv.html

# scvi.external.stereoscope.SpatialDeconv

class scvi.external.stereoscope.SpatialDeconv(*n_spots*, *sc_params*, *prior_weight='n_obs'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L121-L265)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Model of single-cell RNA-sequencing data for deconvolution of spatial transcriptomics.

Reimplementation of the STModel module of Stereoscope \[[Andersson *et al.*, 2020](https://docs.scvi-tools.org/en/stable/references.html#id8 "Alma Andersson, Joseph Bergenstråhle, Michaela Asp, Ludvig Bergenstråhle, Aleksandra Jurek, José Fernández Navarro, and Joakim Lundeberg. Single-cell and spatial transcriptomics enables probabilistic inference of cell type topography. Communications Biology, October 2020. doi:10.1038/s42003-020-01247-y.")\]: [almaan/stereoscope](https://github.com/almaan/stereoscope/blob/master/stsc/models.py).

Parameters:
**n_spots** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input spots

**sc_params** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]
Tuple of ndarray of shapes \[(n_genes, n_labels), (n_genes)\] containing the dictionary and log dispersion parameters

**prior_weight** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'n_obs'`, `'minibatch'`\] (default: `'n_obs'`)
Whether to sample the minibatch by the number of total observations or the minibatch size

## Attributes table

|                                                                                                                    |     |
|--------------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.stereoscope.SpatialDeconv.training "scvi.external.stereoscope.SpatialDeconv.training") |     |

## Methods table

|                                                                                                                                                                             |                                                                  |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------|
| [`generative`](#scvi.external.stereoscope.SpatialDeconv.generative "scvi.external.stereoscope.SpatialDeconv.generative")(x, ind_x)                                          | Build the deconvolution model for every cell in the minibatch.   |
| [`get_ct_specific_expression`](#scvi.external.stereoscope.SpatialDeconv.get_ct_specific_expression "scvi.external.stereoscope.SpatialDeconv.get_ct_specific_expression")(y) | Returns cell-type-specific gene expression at the queried spots. |
| [`get_proportions`](#scvi.external.stereoscope.SpatialDeconv.get_proportions "scvi.external.stereoscope.SpatialDeconv.get_proportions")(\[keep_noise\])                     | Returns the loadings.                                            |
| [`inference`](#scvi.external.stereoscope.SpatialDeconv.inference "scvi.external.stereoscope.SpatialDeconv.inference")()                                                     | Inference.                                                       |
| [`loss`](#scvi.external.stereoscope.SpatialDeconv.loss "scvi.external.stereoscope.SpatialDeconv.loss")(tensors, inference_outputs, ...\[, ...\])                            | Loss computation.                                                |
| [`sample`](#scvi.external.stereoscope.SpatialDeconv.sample "scvi.external.stereoscope.SpatialDeconv.sample")(tensors\[, n_samples, library_size\])                          | Sample from the model.                                           |

## Attributes

SpatialDeconv.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

SpatialDeconv.generative(*x*, *ind_x*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L190-L206)
Build the deconvolution model for every cell in the minibatch.

<!-- -->

SpatialDeconv.get_ct_specific_expression(*y*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L250-L265)
Returns cell-type-specific gene expression at the queried spots.

Parameters:
**y**
cell types

<!-- -->

SpatialDeconv.get_proportions(*keep_noise=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L162-L172)
Returns the loadings.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

<!-- -->

SpatialDeconv.inference()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L185-L188)
Inference.

<!-- -->

SpatialDeconv.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*, *n_obs=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L208-L238)
Loss computation.

<!-- -->

SpatialDeconv.sample(*tensors*, *n_samples=1*, *library_size=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L240-L248)
Sample from the model.
