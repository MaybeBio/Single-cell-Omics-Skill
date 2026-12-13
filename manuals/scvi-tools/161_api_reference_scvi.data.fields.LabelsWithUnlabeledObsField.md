# scvi.data.fields.LabelsWithUnlabeledObsField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.LabelsWithUnlabeledObsField.html

# scvi.data.fields.LabelsWithUnlabeledObsField

class scvi.data.fields.LabelsWithUnlabeledObsField(*registry_key*, *obs_key*, *unlabeled_category*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_scanvi.py#L14-L110)
An AnnDataField for labels which include explicitly unlabeled cells.

Remaps the unlabeled category to the final index if present in labels. The unlabeled category is a specific category name specified by the user.

Parameters:
**registry_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Key to register field under in data registry.

**obs_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
Key to access the field in the AnnData obs mapping. If None, defaults to `registry_key`.

**unlabeled_category** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")
Value assigned to unlabeled cells.

## Attributes table

|                                                                                                                                                                           |                                                                       |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`CATEGORICAL_MAPPING_KEY`](#scvi.data.fields.LabelsWithUnlabeledObsField.CATEGORICAL_MAPPING_KEY "scvi.data.fields.LabelsWithUnlabeledObsField.CATEGORICAL_MAPPING_KEY") |                                                                       |
| [`ORIGINAL_ATTR_KEY`](#scvi.data.fields.LabelsWithUnlabeledObsField.ORIGINAL_ATTR_KEY "scvi.data.fields.LabelsWithUnlabeledObsField.ORIGINAL_ATTR_KEY")                   |                                                                       |
| [`UNLABELED_CATEGORY`](#scvi.data.fields.LabelsWithUnlabeledObsField.UNLABELED_CATEGORY "scvi.data.fields.LabelsWithUnlabeledObsField.UNLABELED_CATEGORY")                |                                                                       |
| [`attr_key`](#scvi.data.fields.LabelsWithUnlabeledObsField.attr_key "scvi.data.fields.LabelsWithUnlabeledObsField.attr_key")                                              | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.LabelsWithUnlabeledObsField.attr_name "scvi.data.fields.LabelsWithUnlabeledObsField.attr_name")                                           | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.LabelsWithUnlabeledObsField.is_empty "scvi.data.fields.LabelsWithUnlabeledObsField.is_empty")                                              | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.LabelsWithUnlabeledObsField.mod_key "scvi.data.fields.LabelsWithUnlabeledObsField.mod_key")                                                 | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.LabelsWithUnlabeledObsField.registry_key "scvi.data.fields.LabelsWithUnlabeledObsField.registry_key")                                  | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                                                               |                                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.LabelsWithUnlabeledObsField.get_data_registry "scvi.data.fields.LabelsWithUnlabeledObsField.get_data_registry")()                     | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.LabelsWithUnlabeledObsField.get_field_data "scvi.data.fields.LabelsWithUnlabeledObsField.get_field_data")(adata)                         | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.LabelsWithUnlabeledObsField.get_summary_stats "scvi.data.fields.LabelsWithUnlabeledObsField.get_summary_stats")(state_registry)       | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.LabelsWithUnlabeledObsField.register_field "scvi.data.fields.LabelsWithUnlabeledObsField.register_field")(adata)                         | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.LabelsWithUnlabeledObsField.transfer_field "scvi.data.fields.LabelsWithUnlabeledObsField.transfer_field")(state_registry, adata_target)  | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.LabelsWithUnlabeledObsField.validate_field "scvi.data.fields.LabelsWithUnlabeledObsField.validate_field")(adata)                         | Validate field.                                                            |
| [`view_state_registry`](#scvi.data.fields.LabelsWithUnlabeledObsField.view_state_registry "scvi.data.fields.LabelsWithUnlabeledObsField.view_state_registry")(state_registry) | View state registry.                                                       |

## Attributes

LabelsWithUnlabeledObsField.CATEGORICAL_MAPPING_KEY = 'categorical_mapping'

<!-- -->

LabelsWithUnlabeledObsField.ORIGINAL_ATTR_KEY = 'original_key'

<!-- -->

LabelsWithUnlabeledObsField.UNLABELED_CATEGORY = 'unlabeled_category'[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_scanvi.py#L30-L30)

<!-- -->

LabelsWithUnlabeledObsField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L66-L68)

<!-- -->

LabelsWithUnlabeledObsField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L62-L64)

<!-- -->

LabelsWithUnlabeledObsField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L70-L72)

<!-- -->

LabelsWithUnlabeledObsField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

LabelsWithUnlabeledObsField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L58-L60)

## Methods

LabelsWithUnlabeledObsField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LabelsWithUnlabeledObsField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

LabelsWithUnlabeledObsField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L244-L248)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LabelsWithUnlabeledObsField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_scanvi.py#L69-L73)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LabelsWithUnlabeledObsField.transfer_field(*state_registry*, *adata_target*, *allow_missing_labels=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_scanvi.py#L75-L110)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

LabelsWithUnlabeledObsField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L175-L179)
Validate field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

LabelsWithUnlabeledObsField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_dataframe_field.py#L250-L275)
View state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
