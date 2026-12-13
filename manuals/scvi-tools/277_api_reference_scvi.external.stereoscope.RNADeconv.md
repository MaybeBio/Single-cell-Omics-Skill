# scvi.external.stereoscope.RNADeconv

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.stereoscope.RNADeconv.html

# scvi.external.stereoscope.RNADeconv

class scvi.external.stereoscope.RNADeconv(*n_genes*, *n_labels*, *\*\*model_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L11-L118)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Model of scRNA-seq for deconvolution of spatial transcriptomics.

Reimplementation of the ScModel module of Stereoscope \[[Andersson *et al.*, 2020](https://docs.scvi-tools.org/en/stable/references.html#id8 "Alma Andersson, Joseph Bergenstråhle, Michaela Asp, Ludvig Bergenstråhle, Aleksandra Jurek, José Fernández Navarro, and Joakim Lundeberg. Single-cell and spatial transcriptomics enables probabilistic inference of cell type topography. Communications Biology, October 2020. doi:10.1038/s42003-020-01247-y.")\]: [almaan/stereoscope](https://github.com/almaan/stereoscope/blob/master/stsc/models.py).

Parameters:
**n_genes** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input genes

**n_labels** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of input cell types

**\*\*model_kwargs**
Additional kwargs

## Attributes table

|                                                                                                            |     |
|------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.stereoscope.RNADeconv.training "scvi.external.stereoscope.RNADeconv.training") |     |

## Methods table

|                                                                                                                                            |                                                                                |
|--------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`generative`](#scvi.external.stereoscope.RNADeconv.generative "scvi.external.stereoscope.RNADeconv.generative")(x, y)                     | Simply build the negative binomial parameters for every cell in the minibatch. |
| [`get_params`](#scvi.external.stereoscope.RNADeconv.get_params "scvi.external.stereoscope.RNADeconv.get_params")()                         | Returns the parameters for feeding into the spatial data.                      |
| [`inference`](#scvi.external.stereoscope.RNADeconv.inference "scvi.external.stereoscope.RNADeconv.inference")()                            | Inference.                                                                     |
| [`loss`](#scvi.external.stereoscope.RNADeconv.loss "scvi.external.stereoscope.RNADeconv.loss")(tensors, inference_outputs, ...\[, ...\])   | Loss computation.                                                              |
| [`sample`](#scvi.external.stereoscope.RNADeconv.sample "scvi.external.stereoscope.RNADeconv.sample")(tensors\[, n_samples, library_size\]) | Sample from the model.                                                         |

## Attributes

RNADeconv.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

RNADeconv.generative(*x*, *y*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L76-L90)
Simply build the negative binomial parameters for every cell in the minibatch.

<!-- -->

RNADeconv.get_params()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L49-L58)
Returns the parameters for feeding into the spatial data.

Return type:
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\]

Returns:
type : [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") list of tensor

<!-- -->

RNADeconv.inference()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L71-L74)
Inference.

<!-- -->

RNADeconv.loss(*tensors*, *inference_outputs*, *generative_outputs*, *kl_weight=1.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L92-L108)
Loss computation.

<!-- -->

RNADeconv.sample(*tensors*, *n_samples=1*, *library_size=1*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/stereoscope/_module.py#L110-L118)
Sample from the model.
