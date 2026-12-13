# scvi.data.fields.ObsmField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.ObsmField.html

# scvi.data.fields.ObsmField

class scvi.data.fields.ObsmField(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L183-L187)
An AnnDataField for an .obsm field in the AnnData data structure.

## Attributes table

|                                                                                                                  |                                                                       |
|------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`COLUMN_NAMES_KEY`](#scvi.data.fields.ObsmField.COLUMN_NAMES_KEY "scvi.data.fields.ObsmField.COLUMN_NAMES_KEY") |                                                                       |
| [`attr_key`](#scvi.data.fields.ObsmField.attr_key "scvi.data.fields.ObsmField.attr_key")                         | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.ObsmField.attr_name "scvi.data.fields.ObsmField.attr_name")                      | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.ObsmField.is_empty "scvi.data.fields.ObsmField.is_empty")                         | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.ObsmField.mod_key "scvi.data.fields.ObsmField.mod_key")                            | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.ObsmField.registry_key "scvi.data.fields.ObsmField.registry_key")             | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                               |                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.ObsmField.get_data_registry "scvi.data.fields.ObsmField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.ObsmField.get_field_data "scvi.data.fields.ObsmField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.ObsmField.get_summary_stats "scvi.data.fields.ObsmField.get_summary_stats")(state_registry)           | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.ObsmField.register_field "scvi.data.fields.ObsmField.register_field")(adata)                             | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.ObsmField.transfer_field "scvi.data.fields.ObsmField.transfer_field")(state_registry, adata_target, ...) | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.ObsmField.validate_field "scvi.data.fields.ObsmField.validate_field")(adata)                             | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.ObsmField.view_state_registry "scvi.data.fields.ObsmField.view_state_registry")(state_registry)     | View the state registry.                                                   |

## Attributes

ObsmField.COLUMN_NAMES_KEY = 'column_names'

<!-- -->

ObsmField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L96-L98)

<!-- -->

ObsmField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L40-L42)

<!-- -->

ObsmField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L100-L102)

<!-- -->

ObsmField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

ObsmField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L36-L38)

## Methods

ObsmField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ObsmField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

ObsmField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L173-L176)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ObsmField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L142-L150)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ObsmField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L152-L171)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ObsmField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L104-L118)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

ObsmField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L178-L180)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
