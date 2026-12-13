# scvi.data.fields.NumericalJointObsField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.NumericalJointObsField.html

# scvi.data.fields.NumericalJointObsField

class scvi.data.fields.NumericalJointObsField(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L353-L357)
An AnnDataField for a collection of numerical .obs fields in the AnnData data structure.

## Attributes table

|                                                                                                                                            |                                                                       |
|--------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`COLUMNS_KEY`](#scvi.data.fields.NumericalJointObsField.COLUMNS_KEY "scvi.data.fields.NumericalJointObsField.COLUMNS_KEY")                |                                                                       |
| [`attr_key`](#scvi.data.fields.NumericalJointObsField.attr_key "scvi.data.fields.NumericalJointObsField.attr_key")                         | The key of the data field within the relevant AnnData attribute.      |
| [`attr_keys`](#scvi.data.fields.NumericalJointObsField.attr_keys "scvi.data.fields.NumericalJointObsField.attr_keys")                      | List of .obs or .var keys that make up this joint field.              |
| [`attr_name`](#scvi.data.fields.NumericalJointObsField.attr_name "scvi.data.fields.NumericalJointObsField.attr_name")                      | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.NumericalJointObsField.is_empty "scvi.data.fields.NumericalJointObsField.is_empty")                         | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.NumericalJointObsField.mod_key "scvi.data.fields.NumericalJointObsField.mod_key")                            | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.NumericalJointObsField.registry_key "scvi.data.fields.NumericalJointObsField.registry_key")             | The key that is referenced by models via a data loader.               |
| [`required`](#scvi.data.fields.NumericalJointObsField.required "scvi.data.fields.NumericalJointObsField.required")                         |                                                                       |
| [`source_attr_name`](#scvi.data.fields.NumericalJointObsField.source_attr_name "scvi.data.fields.NumericalJointObsField.source_attr_name") |                                                                       |

## Methods table

|                                                                                                                                                                         |                                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.NumericalJointObsField.get_data_registry "scvi.data.fields.NumericalJointObsField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.NumericalJointObsField.get_field_data "scvi.data.fields.NumericalJointObsField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.NumericalJointObsField.get_summary_stats "scvi.data.fields.NumericalJointObsField.get_summary_stats")(\_state_registry)         | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.NumericalJointObsField.register_field "scvi.data.fields.NumericalJointObsField.register_field")(adata)                             | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.NumericalJointObsField.transfer_field "scvi.data.fields.NumericalJointObsField.transfer_field")(state_registry, adata_target, ...) | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.NumericalJointObsField.validate_field "scvi.data.fields.NumericalJointObsField.validate_field")(adata)                             | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.NumericalJointObsField.view_state_registry "scvi.data.fields.NumericalJointObsField.view_state_registry")(state_registry)     | View the state registry.                                                   |

## Attributes

NumericalJointObsField.COLUMNS_KEY = 'columns'

<!-- -->

NumericalJointObsField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L270-L272)

<!-- -->

NumericalJointObsField.attr_keys[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L265-L268)
List of .obs or .var keys that make up this joint field.

<!-- -->

NumericalJointObsField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L257-L259)

<!-- -->

NumericalJointObsField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L274-L276)

<!-- -->

NumericalJointObsField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

NumericalJointObsField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L36-L38)

<!-- -->

NumericalJointObsField.required[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L278-L280)

<!-- -->

NumericalJointObsField.source_attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L261-L263)

## Methods

NumericalJointObsField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointObsField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

NumericalJointObsField.get_summary_stats(*\_state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L330-L333)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointObsField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L314-L318)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointObsField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L320-L328)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

NumericalJointObsField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L240-L249)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

NumericalJointObsField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L335-L350)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
