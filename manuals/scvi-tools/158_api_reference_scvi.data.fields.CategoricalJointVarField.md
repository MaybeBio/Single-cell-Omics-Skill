# scvi.data.fields.CategoricalJointVarField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.CategoricalJointVarField.html

# scvi.data.fields.CategoricalJointVarField

class scvi.data.fields.CategoricalJointVarField(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L514-L518)
An AnnDataField for a collection of categorical .var fields in AnnData.

## Attributes table

|                                                                                                                                                |                                                                       |
|------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`FIELD_KEYS_KEY`](#scvi.data.fields.CategoricalJointVarField.FIELD_KEYS_KEY "scvi.data.fields.CategoricalJointVarField.FIELD_KEYS_KEY")       |                                                                       |
| [`MAPPINGS_KEY`](#scvi.data.fields.CategoricalJointVarField.MAPPINGS_KEY "scvi.data.fields.CategoricalJointVarField.MAPPINGS_KEY")             |                                                                       |
| [`N_CATS_PER_KEY`](#scvi.data.fields.CategoricalJointVarField.N_CATS_PER_KEY "scvi.data.fields.CategoricalJointVarField.N_CATS_PER_KEY")       |                                                                       |
| [`attr_key`](#scvi.data.fields.CategoricalJointVarField.attr_key "scvi.data.fields.CategoricalJointVarField.attr_key")                         | The key of the data field within the relevant AnnData attribute.      |
| [`attr_keys`](#scvi.data.fields.CategoricalJointVarField.attr_keys "scvi.data.fields.CategoricalJointVarField.attr_keys")                      | List of .obs or .var keys that make up this joint field.              |
| [`attr_name`](#scvi.data.fields.CategoricalJointVarField.attr_name "scvi.data.fields.CategoricalJointVarField.attr_name")                      | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.CategoricalJointVarField.is_empty "scvi.data.fields.CategoricalJointVarField.is_empty")                         | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.CategoricalJointVarField.mod_key "scvi.data.fields.CategoricalJointVarField.mod_key")                            | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.CategoricalJointVarField.registry_key "scvi.data.fields.CategoricalJointVarField.registry_key")             | The key that is referenced by models via a data loader.               |
| [`required`](#scvi.data.fields.CategoricalJointVarField.required "scvi.data.fields.CategoricalJointVarField.required")                         |                                                                       |
| [`source_attr_name`](#scvi.data.fields.CategoricalJointVarField.source_attr_name "scvi.data.fields.CategoricalJointVarField.source_attr_name") |                                                                       |

## Methods table

|                                                                                                                                                                         |                                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.CategoricalJointVarField.get_data_registry "scvi.data.fields.CategoricalJointVarField.get_data_registry")()                     | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.CategoricalJointVarField.get_field_data "scvi.data.fields.CategoricalJointVarField.get_field_data")(adata)                         | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.CategoricalJointVarField.get_summary_stats "scvi.data.fields.CategoricalJointVarField.get_summary_stats")(\_state_registry)     | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.CategoricalJointVarField.register_field "scvi.data.fields.CategoricalJointVarField.register_field")(adata)                         | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.CategoricalJointVarField.transfer_field "scvi.data.fields.CategoricalJointVarField.transfer_field")(state_registry, adata_target)  | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.CategoricalJointVarField.validate_field "scvi.data.fields.CategoricalJointVarField.validate_field")(adata)                         | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.CategoricalJointVarField.view_state_registry "scvi.data.fields.CategoricalJointVarField.view_state_registry")(state_registry) | View the state registry.                                                   |

## Attributes

CategoricalJointVarField.FIELD_KEYS_KEY = 'field_keys'

<!-- -->

CategoricalJointVarField.MAPPINGS_KEY = 'mappings'

<!-- -->

CategoricalJointVarField.N_CATS_PER_KEY = 'n_cats_per_key'

<!-- -->

CategoricalJointVarField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L270-L272)

<!-- -->

CategoricalJointVarField.attr_keys[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L265-L268)
List of .obs or .var keys that make up this joint field.

<!-- -->

CategoricalJointVarField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L257-L259)

<!-- -->

CategoricalJointVarField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L274-L276)

<!-- -->

CategoricalJointVarField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

CategoricalJointVarField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L36-L38)

<!-- -->

CategoricalJointVarField.required[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L278-L280)

<!-- -->

CategoricalJointVarField.source_attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L261-L263)

## Methods

CategoricalJointVarField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalJointVarField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

CategoricalJointVarField.get_summary_stats(*\_state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L468-L474)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalJointVarField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L437-L441)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalJointVarField.transfer_field(*state_registry*, *adata_target*, *extend_categories=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L443-L466)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalJointVarField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L240-L249)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

CategoricalJointVarField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L476-L504)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
