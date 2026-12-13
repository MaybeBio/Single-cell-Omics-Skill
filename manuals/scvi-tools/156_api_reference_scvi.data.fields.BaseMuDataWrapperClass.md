# scvi.data.fields.BaseMuDataWrapperClass

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html

# scvi.data.fields.BaseMuDataWrapperClass

class scvi.data.fields.BaseMuDataWrapperClass(*mod_key=None*, *mod_required=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L12-L109)
A wrapper class that adds MuData support for an AnnDataField.

The wrapper class makes calls to the `self.adata_field` instance using the appropriate modality and allows for manipulation at the MuData object level.

Parameters:
**mod_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Modality key where data is stored. If `None`, uses the top level MuData object attributes.

**mod_required** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
If `True`, raises `ValueError` when `mod_key` is `None`.

## Attributes table

|                                                                                                                                |                                                                                 |
|--------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`adata_field`](#scvi.data.fields.BaseMuDataWrapperClass.adata_field "scvi.data.fields.BaseMuDataWrapperClass.adata_field")    | class"`~scvi.data.fields.AnnDataField` instance that this class instance wraps. |
| [`attr_key`](#scvi.data.fields.BaseMuDataWrapperClass.attr_key "scvi.data.fields.BaseMuDataWrapperClass.attr_key")             | The key of the data field within the relevant AnnData/MuData attribute.         |
| [`attr_name`](#scvi.data.fields.BaseMuDataWrapperClass.attr_name "scvi.data.fields.BaseMuDataWrapperClass.attr_name")          | The name of the AnnData/MuData attribute where the data is stored.              |
| [`is_empty`](#scvi.data.fields.BaseMuDataWrapperClass.is_empty "scvi.data.fields.BaseMuDataWrapperClass.is_empty")             | Returns True if the field is empty as a function of its kwargs.                 |
| [`mod_key`](#scvi.data.fields.BaseMuDataWrapperClass.mod_key "scvi.data.fields.BaseMuDataWrapperClass.mod_key")                | The modality key of the data field within the MuData (if applicable).           |
| [`registry_key`](#scvi.data.fields.BaseMuDataWrapperClass.registry_key "scvi.data.fields.BaseMuDataWrapperClass.registry_key") | The key that is referenced by models via a data loader.                         |

## Methods table

|                                                                                                                                                                         |                                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.BaseMuDataWrapperClass.get_data_registry "scvi.data.fields.BaseMuDataWrapperClass.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field.    |
| [`get_field_data`](#scvi.data.fields.BaseMuDataWrapperClass.get_field_data "scvi.data.fields.BaseMuDataWrapperClass.get_field_data")(adata)                             | Returns the requested data as determined by the field.                        |
| [`get_modality`](#scvi.data.fields.BaseMuDataWrapperClass.get_modality "scvi.data.fields.BaseMuDataWrapperClass.get_modality")(mdata)                                   | Fetches the appropriate modality from the MuData object using `self.mod_key`. |
| [`get_summary_stats`](#scvi.data.fields.BaseMuDataWrapperClass.get_summary_stats "scvi.data.fields.BaseMuDataWrapperClass.get_summary_stats")(state_registry)           | Get summary stats.                                                            |
| [`preregister`](#scvi.data.fields.BaseMuDataWrapperClass.preregister "scvi.data.fields.BaseMuDataWrapperClass.preregister")(mdata)                                      | Function that is called prior to registering fields.                          |
| [`register_field`](#scvi.data.fields.BaseMuDataWrapperClass.register_field "scvi.data.fields.BaseMuDataWrapperClass.register_field")(mdata)                             | Register the field.                                                           |
| [`transfer_field`](#scvi.data.fields.BaseMuDataWrapperClass.transfer_field "scvi.data.fields.BaseMuDataWrapperClass.transfer_field")(state_registry, mdata_target, ...) | Transfer the field.                                                           |
| [`validate_field`](#scvi.data.fields.BaseMuDataWrapperClass.validate_field "scvi.data.fields.BaseMuDataWrapperClass.validate_field")(mdata)                             | Validate the field.                                                           |
| [`view_state_registry`](#scvi.data.fields.BaseMuDataWrapperClass.view_state_registry "scvi.data.fields.BaseMuDataWrapperClass.view_state_registry")(state_registry)     | View the state registry.                                                      |

## Attributes

BaseMuDataWrapperClass.adata_field[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L34-L37)
class”`~scvi.data.fields.AnnDataField` instance that this class instance wraps.

<!-- -->

BaseMuDataWrapperClass.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L54-L57)
The key of the data field within the relevant AnnData/MuData attribute.

<!-- -->

BaseMuDataWrapperClass.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L49-L52)
The name of the AnnData/MuData attribute where the data is stored.

<!-- -->

BaseMuDataWrapperClass.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L59-L61)

<!-- -->

BaseMuDataWrapperClass.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L44-L47)
The modality key of the data field within the MuData (if applicable).

<!-- -->

BaseMuDataWrapperClass.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L39-L42)
The key that is referenced by models via a data loader.

## Methods

BaseMuDataWrapperClass.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

BaseMuDataWrapperClass.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

BaseMuDataWrapperClass.get_modality(*mdata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L63-L72)
Fetches the appropriate modality from the MuData object using `self.mod_key`.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")

<!-- -->

BaseMuDataWrapperClass.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L103-L105)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

BaseMuDataWrapperClass.preregister(*mdata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L81-L89)
Function that is called prior to registering fields.

Function that is be called at the beginning of [`register_field()`](#scvi.data.fields.BaseMuDataWrapperClass.register_field "scvi.data.fields.BaseMuDataWrapperClass.register_field") and [`transfer_field()`](#scvi.data.fields.BaseMuDataWrapperClass.transfer_field "scvi.data.fields.BaseMuDataWrapperClass.transfer_field"). Used when data manipulation is necessary across modalities.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

BaseMuDataWrapperClass.register_field(*mdata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L91-L95)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

BaseMuDataWrapperClass.transfer_field(*state_registry*, *mdata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L97-L101)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

BaseMuDataWrapperClass.validate_field(*mdata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L74-L79)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

BaseMuDataWrapperClass.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L107-L109)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
