# scvi.data.fields.NumericalJointVarField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.NumericalJointVarField.html

# scvi.data.fields.NumericalJointVarField

class scvi.data.fields.NumericalJointVarField(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L360-L364)
An AnnDataField for a collection of numerical .var fields in the AnnData data structure.

## Attributes table

|                                                                                                                                            |                                                                       |
|--------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`COLUMNS_KEY`](#scvi.data.fields.NumericalJointVarField.COLUMNS_KEY "scvi.data.fields.NumericalJointVarField.COLUMNS_KEY")                |                                                                       |
| [`attr_key`](#scvi.data.fields.NumericalJointVarField.attr_key "scvi.data.fields.NumericalJointVarField.attr_key")                         | The key of the data field within the relevant AnnData attribute.      |
| [`attr_keys`](#scvi.data.fields.NumericalJointVarField.attr_keys "scvi.data.fields.NumericalJointVarField.attr_keys")                      | List of .obs or .var keys that make up this joint field.              |
| [`attr_name`](#scvi.data.fields.NumericalJointVarField.attr_name "scvi.data.fields.NumericalJointVarField.attr_name")                      | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.NumericalJointVarField.is_empty "scvi.data.fields.NumericalJointVarField.is_empty")                         | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.NumericalJointVarField.mod_key "scvi.data.fields.NumericalJointVarField.mod_key")                            | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.NumericalJointVarField.registry_key "scvi.data.fields.NumericalJointVarField.registry_key")             | The key that is referenced by models via a data loader.               |
| [`required`](#scvi.data.fields.NumericalJointVarField.required "scvi.data.fields.NumericalJointVarField.required")                         |                                                                       |
| [`source_attr_name`](#scvi.data.fields.NumericalJointVarField.source_attr_name "scvi.data.fields.NumericalJointVarField.source_attr_name") |                                                                       |

## Methods table

|                                                                                                                                                                         |                                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.NumericalJointVarField.get_data_registry "scvi.data.fields.NumericalJointVarField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.NumericalJointVarField.get_field_data "scvi.data.fields.NumericalJointVarField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.NumericalJointVarField.get_summary_stats "scvi.data.fields.NumericalJointVarField.get_summary_stats")(\_state_registry)         | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.NumericalJointVarField.register_field "scvi.data.fields.NumericalJointVarField.register_field")(adata)                             | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.NumericalJointVarField.transfer_field "scvi.data.fields.NumericalJointVarField.transfer_field")(state_registry, adata_target, ...) | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.NumericalJointVarField.validate_field "scvi.data.fields.NumericalJointVarField.validate_field")(adata)                             | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.NumericalJointVarField.view_state_registry "scvi.data.fields.NumericalJointVarField.view_state_registry")(state_registry)     | View the state registry.                                                   |

## Attributes

NumericalJointVarField.COLUMNS_KEY = 'columns'

<!-- -->

NumericalJointVarField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L270-L272)

<!-- -->

NumericalJointVarField.attr_keys[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L265-L268)
List of .obs or .var keys that make up this joint field.

<!-- -->

NumericalJointVarField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L257-L259)

<!-- -->

NumericalJointVarField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L274-L276)

<!-- -->

NumericalJointVarField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

NumericalJointVarField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L36-L38)

<!-- -->

NumericalJointVarField.required[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L278-L280)

<!-- -->

NumericalJointVarField.source_attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L261-L263)

## Methods

NumericalJointVarField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointVarField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

NumericalJointVarField.get_summary_stats(*\_state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L330-L333)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointVarField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L314-L318)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointVarField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L320-L328)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointVarField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L240-L249)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

NumericalJointVarField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L335-L350)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
