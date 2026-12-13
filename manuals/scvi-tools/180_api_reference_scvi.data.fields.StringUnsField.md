# scvi.data.fields.StringUnsField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.StringUnsField.html

# scvi.data.fields.StringUnsField

class scvi.data.fields.StringUnsField(*registry_key*, *uns_key*, *required=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L55-L84)
An AnnDataField for string .uns attributes in the AnnData data structure.

## Attributes table

|                                                                                                                |                                                                       |
|----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`attr_key`](#scvi.data.fields.StringUnsField.attr_key "scvi.data.fields.StringUnsField.attr_key")             | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.StringUnsField.attr_name "scvi.data.fields.StringUnsField.attr_name")          | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.StringUnsField.is_empty "scvi.data.fields.StringUnsField.is_empty")             | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.StringUnsField.mod_key "scvi.data.fields.StringUnsField.mod_key")                | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.StringUnsField.registry_key "scvi.data.fields.StringUnsField.registry_key") | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                                         |                                                                            |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.StringUnsField.get_data_registry "scvi.data.fields.StringUnsField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.StringUnsField.get_field_data "scvi.data.fields.StringUnsField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.StringUnsField.get_summary_stats "scvi.data.fields.StringUnsField.get_summary_stats")(\_state_registry)         | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.StringUnsField.register_field "scvi.data.fields.StringUnsField.register_field")(adata)                             | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.StringUnsField.transfer_field "scvi.data.fields.StringUnsField.transfer_field")(state_registry, adata_target, ...) | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.StringUnsField.validate_field "scvi.data.fields.StringUnsField.validate_field")(adata)                             | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.StringUnsField.view_state_registry "scvi.data.fields.StringUnsField.view_state_registry")(\_state_registry)   | View the state registry.                                                   |

## Attributes

StringUnsField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L46-L48)

<!-- -->

StringUnsField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L42-L44)

<!-- -->

StringUnsField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L50-L52)

<!-- -->

StringUnsField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

StringUnsField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L38-L40)

## Methods

StringUnsField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

StringUnsField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

StringUnsField.get_summary_stats(*\_state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L78-L80)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

StringUnsField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L64-L66)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

StringUnsField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L68-L76)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

StringUnsField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L58-L62)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

StringUnsField.view_state_registry(*\_state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_uns_field.py#L82-L84)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
