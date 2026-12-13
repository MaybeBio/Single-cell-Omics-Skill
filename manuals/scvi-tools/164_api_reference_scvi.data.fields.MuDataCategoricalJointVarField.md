# scvi.data.fields.MuDataCategoricalJointVarField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.MuDataCategoricalJointVarField.html

# scvi.data.fields.MuDataCategoricalJointVarField

class scvi.data.fields.MuDataCategoricalJointVarField(*\*args*, *mod_key=None*, *mod_required=False*, *\*\*kwargs*)

## Attributes table

|                                                                                                                                                |                                                                                 |
|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`adata_field`](#scvi.data.fields.MuDataCategoricalJointVarField.adata_field "scvi.data.fields.MuDataCategoricalJointVarField.adata_field")    | class"`~scvi.data.fields.AnnDataField` instance that this class instance wraps. |
| [`attr_key`](#scvi.data.fields.MuDataCategoricalJointVarField.attr_key "scvi.data.fields.MuDataCategoricalJointVarField.attr_key")             | The key of the data field within the relevant AnnData/MuData attribute.         |
| [`attr_name`](#scvi.data.fields.MuDataCategoricalJointVarField.attr_name "scvi.data.fields.MuDataCategoricalJointVarField.attr_name")          | The name of the AnnData/MuData attribute where the data is stored.              |
| [`is_empty`](#scvi.data.fields.MuDataCategoricalJointVarField.is_empty "scvi.data.fields.MuDataCategoricalJointVarField.is_empty")             | Returns True if the field is empty as a function of its kwargs.                 |
| [`mod_key`](#scvi.data.fields.MuDataCategoricalJointVarField.mod_key "scvi.data.fields.MuDataCategoricalJointVarField.mod_key")                | The modality key of the data field within the MuData (if applicable).           |
| [`registry_key`](#scvi.data.fields.MuDataCategoricalJointVarField.registry_key "scvi.data.fields.MuDataCategoricalJointVarField.registry_key") | The key that is referenced by models via a data loader.                         |

## Methods table

|                                                                                                                                                                                         |                                                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.MuDataCategoricalJointVarField.get_data_registry "scvi.data.fields.MuDataCategoricalJointVarField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field.    |
| [`get_field_data`](#scvi.data.fields.MuDataCategoricalJointVarField.get_field_data "scvi.data.fields.MuDataCategoricalJointVarField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                        |
| [`get_modality`](#scvi.data.fields.MuDataCategoricalJointVarField.get_modality "scvi.data.fields.MuDataCategoricalJointVarField.get_modality")(mdata)                                   | Fetches the appropriate modality from the MuData object using `self.mod_key`. |
| [`get_summary_stats`](#scvi.data.fields.MuDataCategoricalJointVarField.get_summary_stats "scvi.data.fields.MuDataCategoricalJointVarField.get_summary_stats")(state_registry)           | Get summary stats.                                                            |
| [`preregister`](#scvi.data.fields.MuDataCategoricalJointVarField.preregister "scvi.data.fields.MuDataCategoricalJointVarField.preregister")(mdata)                                      | Function that is called prior to registering fields.                          |
| [`register_field`](#scvi.data.fields.MuDataCategoricalJointVarField.register_field "scvi.data.fields.MuDataCategoricalJointVarField.register_field")(mdata)                             | Register the field.                                                           |
| [`transfer_field`](#scvi.data.fields.MuDataCategoricalJointVarField.transfer_field "scvi.data.fields.MuDataCategoricalJointVarField.transfer_field")(state_registry, mdata_target, ...) | Transfer the field.                                                           |
| [`validate_field`](#scvi.data.fields.MuDataCategoricalJointVarField.validate_field "scvi.data.fields.MuDataCategoricalJointVarField.validate_field")(mdata)                             | Validate the field.                                                           |
| [`view_state_registry`](#scvi.data.fields.MuDataCategoricalJointVarField.view_state_registry "scvi.data.fields.MuDataCategoricalJointVarField.view_state_registry")(state_registry)     | View the state registry.                                                      |

## Attributes

MuDataCategoricalJointVarField.adata_field
class”`~scvi.data.fields.AnnDataField` instance that this class instance wraps.

<!-- -->

MuDataCategoricalJointVarField.attr_key
The key of the data field within the relevant AnnData/MuData attribute.

<!-- -->

MuDataCategoricalJointVarField.attr_name
The name of the AnnData/MuData attribute where the data is stored.

<!-- -->

MuDataCategoricalJointVarField.is_empty

<!-- -->

MuDataCategoricalJointVarField.mod_key
The modality key of the data field within the MuData (if applicable).

<!-- -->

MuDataCategoricalJointVarField.registry_key
The key that is referenced by models via a data loader.

## Methods

MuDataCategoricalJointVarField.get_data_registry()
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointVarField.get_field_data(*adata*)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

MuDataCategoricalJointVarField.get_modality(*mdata*)
Fetches the appropriate modality from the MuData object using `self.mod_key`.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")

<!-- -->

MuDataCategoricalJointVarField.get_summary_stats(*state_registry*)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointVarField.preregister(*mdata*)
Function that is called prior to registering fields.

Function that is be called at the beginning of [`register_field()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html#scvi.data.fields.BaseMuDataWrapperClass.register_field "scvi.data.fields.BaseMuDataWrapperClass.register_field") and [`transfer_field()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html#scvi.data.fields.BaseMuDataWrapperClass.transfer_field "scvi.data.fields.BaseMuDataWrapperClass.transfer_field"). Used when data manipulation is necessary across modalities.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointVarField.register_field(*mdata*)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointVarField.transfer_field(*state_registry*, *mdata_target*, *\*\*kwargs*)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointVarField.validate_field(*mdata*)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointVarField.view_state_registry(*state_registry*)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
