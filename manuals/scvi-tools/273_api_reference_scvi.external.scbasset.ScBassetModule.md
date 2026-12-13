# scvi.external.scbasset.ScBassetModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.scbasset.ScBassetModule.html

# scvi.external.scbasset.ScBassetModule

class scvi.external.scbasset.ScBassetModule(*n_cells*, *batch_ids=None*, *n_filters_init=288*, *n_repeat_blocks_tower=6*, *filters_mult=1.122*, *n_filters_pre_bottleneck=256*, *n_bottleneck_layer=32*, *batch_norm=True*, *dropout=0.0*, *l2_reg_cell_embedding=0.0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scbasset/_module.py#L195-L400)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

PyTorch implementation of ScBasset \[[Yuan and Kelley, 2022](https://docs.scvi-tools.org/en/stable/references.html#id38 "Han Yuan and David R. Kelley. Scbasset: sequence-based modeling of single-cell atac-seq using convolutional neural networks. Nature Methods, 19(9):1088–1096, 2022.")\].

Original implementation in Keras: [calico/scBasset](https://github.com/calico/scBasset)

Parameters:
**n_cells** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")
Number of cells to predict region accessibility

**batch_ids** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Array of (n_cells,) with batch ids for each cell

**n_filters_init** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `288`)
Number of filters for the initial conv layer

**n_repeat_blocks_tower** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `6`)
Number of layers in the convolutional tower

**filters_mult** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.122`)
Proportion by which the number of filters should increase in the convolutional tower

**n_bottleneck_layer** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `32`)
Size of the bottleneck layer

**batch_norm** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to apply batch norm across model layers

**dropout** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
Dropout rate across layers, by default we do not do it for convolutional layers, but we do it for the dense layers

**l2_reg_cell_embedding** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.0`)
L2 regularization for the cell embedding layer

## Attributes table

|                                                                                                                |     |
|----------------------------------------------------------------------------------------------------------------|-----|
| [`training`](#scvi.external.scbasset.ScBassetModule.training "scvi.external.scbasset.ScBassetModule.training") |     |

## Methods table

|                                                                                                                                        |                                  |
|----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| [`generative`](#scvi.external.scbasset.ScBassetModule.generative "scvi.external.scbasset.ScBassetModule.generative")(region_embedding) | Generative method for the model. |
| [`inference`](#scvi.external.scbasset.ScBassetModule.inference "scvi.external.scbasset.ScBassetModule.inference")(dna_code)            | Inference method for the model.  |
| [`loss`](#scvi.external.scbasset.ScBassetModule.loss "scvi.external.scbasset.ScBassetModule.loss")(tensors, inference_outputs, ...)    | Loss function for the model.     |

## Attributes

ScBassetModule.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

ScBassetModule.generative(*region_embedding*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scbasset/_module.py#L366-L375)
Generative method for the model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

ScBassetModule.inference(*dna_code*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scbasset/_module.py#L296-L325)
Inference method for the model.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))")\]

<!-- -->

ScBassetModule.loss(*tensors*, *inference_outputs*, *generative_outputs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scbasset/_module.py#L377-L400)
Loss function for the model.

Return type:
[`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base._base_module.LossOutput")
