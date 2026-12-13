# scvi.data.fields.CategoricalVarField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.CategoricalVarField.html

# scvi.data.fields.CategoricalVarField

class scvi.data.fields.CategoricalVarField(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L285-L289)
An AnnDataField for categorical .var attributes in the AnnData data structure.

## Attributes table

|                                                                                                                                                           |                                                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`CATEGORICAL_MAPPING_KEY`](#scvi.data.fields.CategoricalVarField.CATEGORICAL_MAPPING_KEY "scvi.data.fields.CategoricalVarField.CATEGORICAL_MAPPING_KEY") |                                                                       |
| [`ORIGINAL_ATTR_KEY`](#scvi.data.fields.CategoricalVarField.ORIGINAL_ATTR_KEY "scvi.data.fields.CategoricalVarField.ORIGINAL_ATTR_KEY")                   |                                                                       |
| [`attr_key`](#scvi.data.fields.CategoricalVarField.attr_key "scvi.data.fields.CategoricalVarField.attr_key")                                              | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.CategoricalVarField.attr_name "scvi.data.fields.CategoricalVarField.attr_name")                                           | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.CategoricalVarField.is_empty "scvi.data.fields.CategoricalVarField.is_empty")                                              | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.CategoricalVarField.mod_key "scvi.data.fields.CategoricalVarField.mod_key")                                                 | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.CategoricalVarField.registry_key "scvi.data.fields.CategoricalVarField.registry_key")                                  | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                                               |                                                                            |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.CategoricalVarField.get_data_registry "scvi.data.fields.CategoricalVarField.get_data_registry")()                     | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.CategoricalVarField.get_field_data "scvi.data.fields.CategoricalVarField.get_field_data")(adata)                         | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.CategoricalVarField.get_summary_stats "scvi.data.fields.CategoricalVarField.get_summary_stats")(state_registry)       | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.CategoricalVarField.register_field "scvi.data.fields.CategoricalVarField.register_field")(adata)                         | Register field.                                                            |
| [`transfer_field`](#scvi.data.fields.CategoricalVarField.transfer_field "scvi.data.fields.CategoricalVarField.transfer_field")(state_registry, adata_target)  | Transfer field from registry to target AnnData.                            |
| [`validate_field`](#scvi.data.fields.CategoricalVarField.validate_field "scvi.data.fields.CategoricalVarField.validate_field")(adata)                         | Validate field.                                                            |
| [`view_state_registry`](#scvi.data.fields.CategoricalVarField.view_state_registry "scvi.data.fields.CategoricalVarField.view_state_registry")(state_registry) | View state registry.                                                       |

## Attributes

CategoricalVarField.CATEGORICAL_MAPPING_KEY = 'categorical_mapping'

<!-- -->

CategoricalVarField.ORIGINAL_ATTR_KEY = 'original_key'

<!-- -->

CategoricalVarField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L66-L68)

<!-- -->

CategoricalVarField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L62-L64)

<!-- -->

CategoricalVarField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L70-L72)

<!-- -->

CategoricalVarField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

CategoricalVarField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L58-L60)

## Methods

CategoricalVarField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalVarField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

CategoricalVarField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L244-L248)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalVarField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L181-L195)
Register field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalVarField.transfer_field(*state_registry*, *adata_target*, *extend_categories=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L197-L242)
Transfer field from registry to target AnnData.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalVarField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L175-L179)
Validate field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

CategoricalVarField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L250-L275)
View state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
