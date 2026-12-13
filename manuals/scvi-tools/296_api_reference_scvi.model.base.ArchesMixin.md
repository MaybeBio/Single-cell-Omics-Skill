# scvi.model.base.ArchesMixin

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.ArchesMixin.html

# scvi.model.base.ArchesMixin

class scvi.model.base.ArchesMixin[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_archesmixin.py#L43-L393)
Universal scArches implementation.

## Methods table

|                                                                                                                                                           |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`load_query_data`](#scvi.model.base.ArchesMixin.load_query_data "scvi.model.base.ArchesMixin.load_query_data")(\[adata, reference_model, ...\])          | Online update of a reference model with scArches algorithm \[[Lotfollahi *et al.*, 2021](https://docs.scvi-tools.org/en/stable/references.html#id28 "Mohammad Lotfollahi, Mohsen Naghipourfar, Malte D. Luecken, Matin Khajavi, Maren Büttner, Marco Wagenstetter, Žiga Avsec, Adam Gayoso, Nir Yosef, Marta Interlandi, Sergei Rybakov, Alexander V. Misharin, and Fabian J. Theis. Mapping single-cell data to reference atlases by transfer learning. Nature Biotechnology, 40(1):121–130, August 2021. doi:10.1038/s41587-021-01001-7.")\]. |
| [`prepare_query_anndata`](#scvi.model.base.ArchesMixin.prepare_query_anndata "scvi.model.base.ArchesMixin.prepare_query_anndata")(adata, reference_model) | Prepare data for query integration.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| [`prepare_query_mudata`](#scvi.model.base.ArchesMixin.prepare_query_mudata "scvi.model.base.ArchesMixin.prepare_query_mudata")(mdata, reference_model)    | Prepare multimodal dataset for query integration.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

## Methods

classmethod ArchesMixin.load_query_data(*adata=None*, *reference_model=None*, *registry=None*, *inplace_subset_query_vars=False*, *accelerator='auto'*, *device='auto'*, *unfrozen=False*, *freeze_dropout=False*, *freeze_expression=True*, *freeze_decoder_first_layer=True*, *freeze_batchnorm_encoder=True*, *freeze_batchnorm_decoder=False*, *freeze_classifier=True*, *transfer_batch=True*, *datamodule=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_archesmixin.py#L46-L237)
Online update of a reference model with scArches algorithm \[[Lotfollahi *et al.*, 2021](https://docs.scvi-tools.org/en/stable/references.html#id28 "Mohammad Lotfollahi, Mohsen Naghipourfar, Malte D. Luecken, Matin Khajavi, Maren Büttner, Marco Wagenstetter, Žiga Avsec, Adam Gayoso, Nir Yosef, Marta Interlandi, Sergei Rybakov, Alexander V. Misharin, and Fabian J. Theis. Mapping single-cell data to reference atlases by transfer learning. Nature Biotechnology, 40(1):121–130, August 2021. doi:10.1038/s41587-021-01001-7.")\].

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") (default: `None`)
AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the `registry`.

**reference_model** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass") (default: `None`)
Either an already instantiated model of the same class or a path to saved outputs for the reference model.

**inplace_subset_query_vars** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to subset and rearrange query vars inplace based on vars used to train the reference model.

**accelerator** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
Supports passing different accelerator types `("cpu", "gpu", "tpu", "ipu", "hpu", "mps, "auto")` as well as custom accelerator instances.

**device** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)
The device to use. Can be set to a non-negative index (`int` or `str`) or `"auto"` for automatic selection based on the chosen accelerator. If set to `"auto"` and `accelerator` is not determined to be `"cpu"`, then `device` will be set to the first available device.

**unfrozen** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Override all other freeze options for a fully unfrozen model

**freeze_dropout** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to freeze dropout during training

**freeze_expression** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Freeze neurons corresponding to expression in first layer

**freeze_decoder_first_layer** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Freeze neurons corresponding to first layer in decoder

**freeze_batchnorm_encoder** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to freeze batchnorm weight and bias during training for encoder

**freeze_batchnorm_decoder** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to freeze batchnorm weight and bias during training for decoder

**freeze_classifier** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to freeze classifier completely. Only applies to `SCANVI`.

**transfer_batch** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Allow for surgery on the batch covariate. Only applies to `SYSVI`.

**datamodule** [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
`EXPERIMENTAL` A [`LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)") instance to use for training in place of the default [`DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter"). Can only be passed in if the model was not initialized with [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)").

<!-- -->

static ArchesMixin.prepare_query_anndata(*adata*, *reference_model*, *return_reference_var_names=False*, *inplace=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_archesmixin.py#L285-L322)
Prepare data for query integration.

This function will return a new AnnData object with padded zeros for missing features, as well as correctly sorted features.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData organized in the same way as data used to train model. It is not necessary to run setup_anndata, as AnnData is validated against the `registry`.

**reference_model** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")
Either an already instantiated model of the same class or a path to saved outputs for the reference model.

**return_reference_var_names** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Only load and return reference var names if True.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to subset and rearrange query vars inplace or return new AnnData.

Return type:
anndata.AnnData \| [`Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
Query adata ready to use in `load_query_data` unless `return_reference_var_names` in which case a pd.Index of reference var names is returned.

<!-- -->

static ArchesMixin.prepare_query_mudata(*mdata*, *reference_model*, *return_reference_var_names=False*, *inplace=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/model/base/_archesmixin.py#L324-L393)
Prepare multimodal dataset for query integration.

This function will return a new MuData object such that the AnnData objects for individual modalities are given padded zeros for missing features, as well as correctly sorted features.

Parameters:
**mdata** [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
MuData organized in the same way as data used to train the model. It is not necessary to run setup_mudata, as MuData is validated against the `registry`.

**reference_model** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")
Either an already instantiated model of the same class or a path to saved outputs for the reference model.

**return_reference_var_names** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Only load and return reference var names if True.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to subset and rearrange query vars inplace or return new MuData.

Return type:
[`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Index`](https://pandas.pydata.org/docs/reference/api/pandas.Index.html#pandas.Index "(in pandas v3.1)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
Query mudata ready to use in `load_query_data` unless `return_reference_var_names` in which case a dictionary of pd.Index of reference var names is returned.
