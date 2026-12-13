# scvi.data.fields.LayerField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.LayerField.html

# scvi.data.fields.LayerField

class scvi.data.fields.LayerField(*registry_key*, *layer*, *is_count_data=True*, *correct_data_format=True*, *check_fragment_counts=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L19-L144)
An AnnDataField for layer or X attributes in the AnnData data structure.

Parameters:
**registry_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Key to register field under in data registry.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
Key to access the field in the AnnData layers mapping. If None, uses the data in .X.

**is_count_data** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, checks if the data are counts during validation.

**correct_data_format** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, checks and corrects that the AnnData field is C_CONTIGUOUS and csr if it is dense numpy or sparse respectively.

**save_column_names**
If True, saves var names to the associated state registry as `column_names`.

## Attributes table

|                                                                                                                    |                                                                       |
|--------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`COLUMN_NAMES_KEY`](#scvi.data.fields.LayerField.COLUMN_NAMES_KEY "scvi.data.fields.LayerField.COLUMN_NAMES_KEY") |                                                                       |
| [`N_CELLS_KEY`](#scvi.data.fields.LayerField.N_CELLS_KEY "scvi.data.fields.LayerField.N_CELLS_KEY")                |                                                                       |
| [`N_OBS_KEY`](#scvi.data.fields.LayerField.N_OBS_KEY "scvi.data.fields.LayerField.N_OBS_KEY")                      |                                                                       |
| [`N_VARS_KEY`](#scvi.data.fields.LayerField.N_VARS_KEY "scvi.data.fields.LayerField.N_VARS_KEY")                   |                                                                       |
| [`attr_key`](#scvi.data.fields.LayerField.attr_key "scvi.data.fields.LayerField.attr_key")                         | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.LayerField.attr_name "scvi.data.fields.LayerField.attr_name")                      | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.LayerField.is_empty "scvi.data.fields.LayerField.is_empty")                         | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.LayerField.mod_key "scvi.data.fields.LayerField.mod_key")                            | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.LayerField.registry_key "scvi.data.fields.LayerField.registry_key")             | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                                 |                                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.LayerField.get_data_registry "scvi.data.fields.LayerField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.LayerField.get_field_data "scvi.data.fields.LayerField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.LayerField.get_summary_stats "scvi.data.fields.LayerField.get_summary_stats")(state_registry)           | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.LayerField.register_field "scvi.data.fields.LayerField.register_field")(adata)                             | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.LayerField.transfer_field "scvi.data.fields.LayerField.transfer_field")(state_registry, adata_target, ...) | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.LayerField.validate_field "scvi.data.fields.LayerField.validate_field")(adata)                             | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.LayerField.view_state_registry "scvi.data.fields.LayerField.view_state_registry")(\_state_registry)   | View the state registry.                                                   |

## Attributes

LayerField.COLUMN_NAMES_KEY = 'column_names'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L40-L40)

<!-- -->

LayerField.N_CELLS_KEY = 'n_cells'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L38-L38)

<!-- -->

LayerField.N_OBS_KEY = 'n_obs'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L37-L37)

<!-- -->

LayerField.N_VARS_KEY = 'n_vars'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L39-L39)

<!-- -->

LayerField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L73-L75)

<!-- -->

LayerField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L69-L71)

<!-- -->

LayerField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L77-L79)

<!-- -->

LayerField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

LayerField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L65-L67)

## Methods

LayerField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LayerField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

LayerField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L135-L140)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LayerField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L111-L120)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LayerField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L122-L133)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LayerField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L81-L109)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

LayerField.view_state_registry(*\_state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_layer_field.py#L142-L144)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
