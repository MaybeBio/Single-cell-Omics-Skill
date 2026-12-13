# scvi.data.fields.CategoricalObsField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.CategoricalObsField.html

# scvi.data.fields.CategoricalObsField

class scvi.data.fields.CategoricalObsField(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L278-L282)
An AnnDataField for categorical .obs attributes in the AnnData data structure.

## Attributes table

|                                                                                                                                                           |                                                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`CATEGORICAL_MAPPING_KEY`](#scvi.data.fields.CategoricalObsField.CATEGORICAL_MAPPING_KEY "scvi.data.fields.CategoricalObsField.CATEGORICAL_MAPPING_KEY") |                                                                       |
| [`ORIGINAL_ATTR_KEY`](#scvi.data.fields.CategoricalObsField.ORIGINAL_ATTR_KEY "scvi.data.fields.CategoricalObsField.ORIGINAL_ATTR_KEY")                   |                                                                       |
| [`attr_key`](#scvi.data.fields.CategoricalObsField.attr_key "scvi.data.fields.CategoricalObsField.attr_key")                                              | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.CategoricalObsField.attr_name "scvi.data.fields.CategoricalObsField.attr_name")                                           | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.CategoricalObsField.is_empty "scvi.data.fields.CategoricalObsField.is_empty")                                              | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.CategoricalObsField.mod_key "scvi.data.fields.CategoricalObsField.mod_key")                                                 | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.CategoricalObsField.registry_key "scvi.data.fields.CategoricalObsField.registry_key")                                  | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                                               |                                                                            |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.CategoricalObsField.get_data_registry "scvi.data.fields.CategoricalObsField.get_data_registry")()                     | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.CategoricalObsField.get_field_data "scvi.data.fields.CategoricalObsField.get_field_data")(adata)                         | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.CategoricalObsField.get_summary_stats "scvi.data.fields.CategoricalObsField.get_summary_stats")(state_registry)       | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.CategoricalObsField.register_field "scvi.data.fields.CategoricalObsField.register_field")(adata)                         | Register field.                                                            |
| [`transfer_field`](#scvi.data.fields.CategoricalObsField.transfer_field "scvi.data.fields.CategoricalObsField.transfer_field")(state_registry, adata_target)  | Transfer field from registry to target AnnData.                            |
| [`validate_field`](#scvi.data.fields.CategoricalObsField.validate_field "scvi.data.fields.CategoricalObsField.validate_field")(adata)                         | Validate field.                                                            |
| [`view_state_registry`](#scvi.data.fields.CategoricalObsField.view_state_registry "scvi.data.fields.CategoricalObsField.view_state_registry")(state_registry) | View state registry.                                                       |

## Attributes

CategoricalObsField.CATEGORICAL_MAPPING_KEY = 'categorical_mapping'

<!-- -->

CategoricalObsField.ORIGINAL_ATTR_KEY = 'original_key'

<!-- -->

CategoricalObsField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L66-L68)

<!-- -->

CategoricalObsField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L62-L64)

<!-- -->

CategoricalObsField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L70-L72)

<!-- -->

CategoricalObsField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

CategoricalObsField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L58-L60)

## Methods

CategoricalObsField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalObsField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

CategoricalObsField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L244-L248)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalObsField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L181-L195)
Register field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalObsField.transfer_field(*state_registry*, *adata_target*, *extend_categories=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L197-L242)
Transfer field from registry to target AnnData.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

CategoricalObsField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L175-L179)
Validate field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

CategoricalObsField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L250-L275)
View state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
