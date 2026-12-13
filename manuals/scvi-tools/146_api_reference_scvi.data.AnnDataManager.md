# scvi.data.AnnDataManager

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html

# scvi.data.AnnDataManager

class scvi.data.AnnDataManager(*fields=None*, *setup_method_args=None*, *validation_checks=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L56-L570)
Provides an interface to validate and process an AnnData object for use in scvi-tools.

A class which wraps a collection of AnnDataField instances and provides an interface to validate and process an AnnData object with respect to the fields.

Parameters:
**fields** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`BaseAnnDataField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseAnnDataField.html#scvi.data.fields.BaseAnnDataField "scvi.data.fields._base_field.BaseAnnDataField")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
List of AnnDataFields to initialize with.

**setup_method_args** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary describing the model and arguments passed in by the user to setup this AnnDataManager.

**validation_checks** [`AnnDataManagerValidationCheck`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManagerValidationCheck.html#scvi.data.AnnDataManagerValidationCheck "scvi.data._manager.AnnDataManagerValidationCheck") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
DataClass specifying which global validation checks to run on the data object.

Examples

    >>> fields = [LayerField("counts", "raw_counts")]
    >>> adata_manager = AnnDataManager(fields=fields)
    >>> adata_manager.register_fields(adata)

Notes

This class is not initialized with a specific AnnData object, but later sets `self.adata` via [`register_fields()`](#scvi.data.AnnDataManager.register_fields "scvi.data.AnnDataManager.register_fields"). This decouples the generalized definition of the scvi-tools interface with the registration of an instance of data.

See further usage examples in the following tutorials:

1.  [Data handling in scvi-tools](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/dev/data_tutorial.html)

## Attributes table

|                                                                                                     |                                                                                 |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`adata_uuid`](#scvi.data.AnnDataManager.adata_uuid "scvi.data.AnnDataManager.adata_uuid")          | Returns the UUID for the AnnData object registered with this instance.          |
| [`data_registry`](#scvi.data.AnnDataManager.data_registry "scvi.data.AnnDataManager.data_registry") | Returns the data registry for the AnnData object registered with this instance. |
| [`registry`](#scvi.data.AnnDataManager.registry "scvi.data.AnnDataManager.registry")                | Returns the top-level registry dictionary for the AnnData object.               |
| [`summary_stats`](#scvi.data.AnnDataManager.summary_stats "scvi.data.AnnDataManager.summary_stats") | Returns the summary stats for the AnnData object registered with this instance. |

## Methods table

|                                                                                                                                                         |                                                                                |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`create_torch_dataset`](#scvi.data.AnnDataManager.create_torch_dataset "scvi.data.AnnDataManager.create_torch_dataset")(\[indices, ...\])              | Creates a torch dataset from the AnnData object registered with this instance. |
| [`get_from_registry`](#scvi.data.AnnDataManager.get_from_registry "scvi.data.AnnDataManager.get_from_registry")(registry_key)                           | Returns the object in AnnData associated with the key in the data registry.    |
| [`get_state_registry`](#scvi.data.AnnDataManager.get_state_registry "scvi.data.AnnDataManager.get_state_registry")(registry_key)                        | Returns the state registry for the AnnDataField registered with this instance. |
| [`register_fields`](#scvi.data.AnnDataManager.register_fields "scvi.data.AnnDataManager.register_fields")(adata\[, source_registry\])                   | Registers each field associated with this instance with the AnnData object.    |
| [`register_new_fields`](#scvi.data.AnnDataManager.register_new_fields "scvi.data.AnnDataManager.register_new_fields")(fields)                           | Register new fields to a manager instance.                                     |
| [`transfer_fields`](#scvi.data.AnnDataManager.transfer_fields "scvi.data.AnnDataManager.transfer_fields")(adata_target, \*\*kwargs)                     | Transfers an existing setup to each field associated with this instance.       |
| [`update_setup_method_args`](#scvi.data.AnnDataManager.update_setup_method_args "scvi.data.AnnDataManager.update_setup_method_args")(setup_method_args) | Update setup method args.                                                      |
| [`validate`](#scvi.data.AnnDataManager.validate "scvi.data.AnnDataManager.validate")()                                                                  | Checks if AnnData was last setup with this AnnDataManager instance.            |
| [`view_registry`](#scvi.data.AnnDataManager.view_registry "scvi.data.AnnDataManager.view_registry")(\[hide_state_registries\])                          | Prints summary of the registry.                                                |
| [`view_setup_method_args`](#scvi.data.AnnDataManager.view_setup_method_args "scvi.data.AnnDataManager.view_setup_method_args")(registry)                | Prints setup kwargs used to produce a given registry.                          |

## Attributes

AnnDataManager.adata_uuid[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L316-L321)
Returns the UUID for the AnnData object registered with this instance.

<!-- -->

AnnDataManager.data_registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L328-L332)
Returns the data registry for the AnnData object registered with this instance.

<!-- -->

AnnDataManager.registry[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L323-L326)
Returns the top-level registry dictionary for the AnnData object.

<!-- -->

AnnDataManager.summary_stats[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L381-L385)
Returns the summary stats for the AnnData object registered with this instance.

## Methods

AnnDataManager.create_torch_dataset(*indices=None*, *data_and_attributes=None*, *load_sparse_tensor=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L334-L370)
Creates a torch dataset from the AnnData object registered with this instance.

Parameters:
**indices** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")\] (default: `None`)
The indices of the observations in the adata to use

**data_and_attributes** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`dtype`](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype "(in NumPy v2.5)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Dictionary with keys representing keys in data registry (`adata_manager.data_registry`) and value equal to the desired numpy loading type (later made into torch tensor) or list of such keys. A list can be used to subset to certain keys in the event that more tensors than needed have been registered. If `None`, defaults to all registered data.

**load_sparse_tensor** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
`EXPERIMENTAL` If `True`, loads data with sparse CSR or CSC layout as a [`Tensor`](https://docs.pytorch.org/docs/master/tensors.html#torch.Tensor "(in PyTorch main (2.13.0a0+git7e49a76 ))") with the same layout. Can lead to speedups in data transfers to GPUs, depending on the sparsity of the data.

Return type:
[`AnnTorchDataset`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnTorchDataset.html#scvi.data.AnnTorchDataset "scvi.data._anntorchdataset.AnnTorchDataset")

Returns:
[`AnnTorchDataset`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnTorchDataset.html#scvi.data.AnnTorchDataset "scvi.data.AnnTorchDataset")

<!-- -->

AnnDataManager.get_from_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L400-L419)
Returns the object in AnnData associated with the key in the data registry.

Parameters:
**registry_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
key of the object to get from `self.data_registry`

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:
The requested data.

<!-- -->

AnnDataManager.get_state_registry(*registry_key*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L421-L429)
Returns the state registry for the AnnDataField registered with this instance.

Return type:
[`attrdict`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.attrdict.html#scvi.utils.attrdict "scvi.utils._attrdict.attrdict")

<!-- -->

AnnDataManager.register_fields(*adata*, *source_registry=None*, *\*\*transfer_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L152-L199)
Registers each field associated with this instance with the AnnData object.

Either registers or transfers the setup from `source_setup_dict` if passed in. Sets `self.adata`.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
AnnData object to be registered.

**source_registry** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Registry created after registering an AnnData using an [`AnnDataManager`](#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object.

**transfer_kwargs**
Additional keywords, which modify transfer behavior. Only applicable if `source_registry` is set.

<!-- -->

AnnDataManager.register_new_fields(*fields*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L237-L264)
Register new fields to a manager instance.

This is useful to augment the functionality of an existing manager.

Parameters:
**fields** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`BaseAnnDataField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseAnnDataField.html#scvi.data.fields.BaseAnnDataField "scvi.data.fields._base_field.BaseAnnDataField")\]\]
List of AnnDataFields to register

<!-- -->

AnnDataManager.transfer_fields(*adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L266-L289)
Transfers an existing setup to each field associated with this instance.

Creates a new [`AnnDataManager`](#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instance with the same set of fields. Then, registers the fields with a target AnnData object, incorporating details of the source registry where necessary (e.g., for validation or modified data setup).

Parameters:
**adata_target** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
AnnData object to be registered.

**kwargs**
Additional keywords, which modify transfer behavior.

Return type:
[`AnnDataManager`](#scvi.data.AnnDataManager "scvi.data._manager.AnnDataManager")

<!-- -->

AnnDataManager.update_setup_method_args(*setup_method_args*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L304-L314)
Update setup method args.

Parameters:
**setup_method_args** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
This is a bit of a misnomer, this is a dict representing kwargs of the setup method that will be used to update the existing values in the registry of this instance.

<!-- -->

AnnDataManager.validate()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L291-L302)
Checks if AnnData was last setup with this AnnDataManager instance.

Reregisters it if not.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

AnnDataManager.view_registry(*hide_state_registries=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L543-L570)
Prints summary of the registry.

Parameters:
**hide_state_registries** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If True, prints a shortened summary without details of each state registry.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

static AnnDataManager.view_setup_method_args(*registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L527-L541)
Prints setup kwargs used to produce a given registry.

Parameters:
**registry** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
Registry produced by an AnnDataManager.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
