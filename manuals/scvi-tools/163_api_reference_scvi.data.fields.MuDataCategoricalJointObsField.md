# scvi.data.fields.MuDataCategoricalJointObsField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.MuDataCategoricalJointObsField.html

# scvi.data.fields.MuDataCategoricalJointObsField

class scvi.data.fields.MuDataCategoricalJointObsField(*\*args*, *mod_key=None*, *mod_required=False*, *\*\*kwargs*)

## Attributes table

|                                                                                                                                                |                                                                                 |
|------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| [`adata_field`](#scvi.data.fields.MuDataCategoricalJointObsField.adata_field "scvi.data.fields.MuDataCategoricalJointObsField.adata_field")    | class"`~scvi.data.fields.AnnDataField` instance that this class instance wraps. |
| [`attr_key`](#scvi.data.fields.MuDataCategoricalJointObsField.attr_key "scvi.data.fields.MuDataCategoricalJointObsField.attr_key")             | The key of the data field within the relevant AnnData/MuData attribute.         |
| [`attr_name`](#scvi.data.fields.MuDataCategoricalJointObsField.attr_name "scvi.data.fields.MuDataCategoricalJointObsField.attr_name")          | The name of the AnnData/MuData attribute where the data is stored.              |
| [`is_empty`](#scvi.data.fields.MuDataCategoricalJointObsField.is_empty "scvi.data.fields.MuDataCategoricalJointObsField.is_empty")             | Returns True if the field is empty as a function of its kwargs.                 |
| [`mod_key`](#scvi.data.fields.MuDataCategoricalJointObsField.mod_key "scvi.data.fields.MuDataCategoricalJointObsField.mod_key")                | The modality key of the data field within the MuData (if applicable).           |
| [`registry_key`](#scvi.data.fields.MuDataCategoricalJointObsField.registry_key "scvi.data.fields.MuDataCategoricalJointObsField.registry_key") | The key that is referenced by models via a data loader.                         |

## Methods table

|                                                                                                                                                                                         |                                                                               |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.MuDataCategoricalJointObsField.get_data_registry "scvi.data.fields.MuDataCategoricalJointObsField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field.    |
| [`get_field_data`](#scvi.data.fields.MuDataCategoricalJointObsField.get_field_data "scvi.data.fields.MuDataCategoricalJointObsField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                        |
| [`get_modality`](#scvi.data.fields.MuDataCategoricalJointObsField.get_modality "scvi.data.fields.MuDataCategoricalJointObsField.get_modality")(mdata)                                   | Fetches the appropriate modality from the MuData object using `self.mod_key`. |
| [`get_summary_stats`](#scvi.data.fields.MuDataCategoricalJointObsField.get_summary_stats "scvi.data.fields.MuDataCategoricalJointObsField.get_summary_stats")(state_registry)           | Get summary stats.                                                            |
| [`preregister`](#scvi.data.fields.MuDataCategoricalJointObsField.preregister "scvi.data.fields.MuDataCategoricalJointObsField.preregister")(mdata)                                      | Function that is called prior to registering fields.                          |
| [`register_field`](#scvi.data.fields.MuDataCategoricalJointObsField.register_field "scvi.data.fields.MuDataCategoricalJointObsField.register_field")(mdata)                             | Register the field.                                                           |
| [`transfer_field`](#scvi.data.fields.MuDataCategoricalJointObsField.transfer_field "scvi.data.fields.MuDataCategoricalJointObsField.transfer_field")(state_registry, mdata_target, ...) | Transfer the field.                                                           |
| [`validate_field`](#scvi.data.fields.MuDataCategoricalJointObsField.validate_field "scvi.data.fields.MuDataCategoricalJointObsField.validate_field")(mdata)                             | Validate the field.                                                           |
| [`view_state_registry`](#scvi.data.fields.MuDataCategoricalJointObsField.view_state_registry "scvi.data.fields.MuDataCategoricalJointObsField.view_state_registry")(state_registry)     | View the state registry.                                                      |

## Attributes

MuDataCategoricalJointObsField.adata_field
class”`~scvi.data.fields.AnnDataField` instance that this class instance wraps.

<!-- -->

MuDataCategoricalJointObsField.attr_key
The key of the data field within the relevant AnnData/MuData attribute.

<!-- -->

MuDataCategoricalJointObsField.attr_name
The name of the AnnData/MuData attribute where the data is stored.

<!-- -->

MuDataCategoricalJointObsField.is_empty

<!-- -->

MuDataCategoricalJointObsField.mod_key
The modality key of the data field within the MuData (if applicable).

<!-- -->

MuDataCategoricalJointObsField.registry_key
The key that is referenced by models via a data loader.

## Methods

MuDataCategoricalJointObsField.get_data_registry()
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointObsField.get_field_data(*adata*)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

MuDataCategoricalJointObsField.get_modality(*mdata*)
Fetches the appropriate modality from the MuData object using `self.mod_key`.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")

<!-- -->

MuDataCategoricalJointObsField.get_summary_stats(*state_registry*)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointObsField.preregister(*mdata*)
Function that is called prior to registering fields.

Function that is be called at the beginning of [`register_field()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html#scvi.data.fields.BaseMuDataWrapperClass.register_field "scvi.data.fields.BaseMuDataWrapperClass.register_field") and [`transfer_field()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html#scvi.data.fields.BaseMuDataWrapperClass.transfer_field "scvi.data.fields.BaseMuDataWrapperClass.transfer_field"). Used when data manipulation is necessary across modalities.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointObsField.register_field(*mdata*)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointObsField.transfer_field(*state_registry*, *mdata_target*, *\*\*kwargs*)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointObsField.validate_field(*mdata*)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

MuDataCategoricalJointObsField.view_state_registry(*state_registry*)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
