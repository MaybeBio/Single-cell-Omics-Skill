# scvi.data.fields.VarmField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.VarmField.html

# scvi.data.fields.VarmField

class scvi.data.fields.VarmField(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L190-L194)
An AnnDataField for a .varm field in the AnnData data structure.

## Attributes table

|                                                                                                                  |                                                                       |
|------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`COLUMN_NAMES_KEY`](#scvi.data.fields.VarmField.COLUMN_NAMES_KEY "scvi.data.fields.VarmField.COLUMN_NAMES_KEY") |                                                                       |
| [`attr_key`](#scvi.data.fields.VarmField.attr_key "scvi.data.fields.VarmField.attr_key")                         | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.VarmField.attr_name "scvi.data.fields.VarmField.attr_name")                      | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.VarmField.is_empty "scvi.data.fields.VarmField.is_empty")                         | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.VarmField.mod_key "scvi.data.fields.VarmField.mod_key")                            | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.VarmField.registry_key "scvi.data.fields.VarmField.registry_key")             | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                               |                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.VarmField.get_data_registry "scvi.data.fields.VarmField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.VarmField.get_field_data "scvi.data.fields.VarmField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.VarmField.get_summary_stats "scvi.data.fields.VarmField.get_summary_stats")(state_registry)           | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.VarmField.register_field "scvi.data.fields.VarmField.register_field")(adata)                             | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.VarmField.transfer_field "scvi.data.fields.VarmField.transfer_field")(state_registry, adata_target, ...) | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.VarmField.validate_field "scvi.data.fields.VarmField.validate_field")(adata)                             | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.VarmField.view_state_registry "scvi.data.fields.VarmField.view_state_registry")(state_registry)     | View the state registry.                                                   |

## Attributes

VarmField.COLUMN_NAMES_KEY = 'column_names'

<!-- -->

VarmField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L96-L98)

<!-- -->

VarmField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L40-L42)

<!-- -->

VarmField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L100-L102)

<!-- -->

VarmField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

VarmField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L36-L38)

## Methods

VarmField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

VarmField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

VarmField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L173-L176)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

VarmField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L142-L150)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

VarmField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L152-L171)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

VarmField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L104-L118)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

VarmField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L178-L180)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
