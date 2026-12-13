# scvi.data.fields.BaseAnnDataField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseAnnDataField.html

# scvi.data.fields.BaseAnnDataField

class scvi.data.fields.BaseAnnDataField[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L12-L147)
Abstract class for a single AnnData/MuData field.

A Field class defines how scvi-tools will map a data field used by a model to an attribute in an AnnData/MuData object.

## Attributes table

|                                                                                                                    |                                                                       |
|--------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`attr_key`](#scvi.data.fields.BaseAnnDataField.attr_key "scvi.data.fields.BaseAnnDataField.attr_key")             | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.BaseAnnDataField.attr_name "scvi.data.fields.BaseAnnDataField.attr_name")          | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.BaseAnnDataField.is_empty "scvi.data.fields.BaseAnnDataField.is_empty")             | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.BaseAnnDataField.mod_key "scvi.data.fields.BaseAnnDataField.mod_key")                | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.BaseAnnDataField.registry_key "scvi.data.fields.BaseAnnDataField.registry_key") | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                                             |                                                                                                                                                                              |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.BaseAnnDataField.get_data_registry "scvi.data.fields.BaseAnnDataField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field.                                                                                                   |
| [`get_field_data`](#scvi.data.fields.BaseAnnDataField.get_field_data "scvi.data.fields.BaseAnnDataField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                                                                                                                       |
| [`get_summary_stats`](#scvi.data.fields.BaseAnnDataField.get_summary_stats "scvi.data.fields.BaseAnnDataField.get_summary_stats")(state_registry)           | Returns a dictionary comprising of summary statistics relevant to the field.                                                                                                 |
| [`register_field`](#scvi.data.fields.BaseAnnDataField.register_field "scvi.data.fields.BaseAnnDataField.register_field")(adata)                             | Sets up the AnnData/MuData object and creates a mapping for scvi-tools models to use.                                                                                        |
| [`transfer_field`](#scvi.data.fields.BaseAnnDataField.transfer_field "scvi.data.fields.BaseAnnDataField.transfer_field")(state_registry, adata_target, ...) | Takes an existing setup dictionary and transfers the same setup to the target AnnData.                                                                                       |
| [`validate_field`](#scvi.data.fields.BaseAnnDataField.validate_field "scvi.data.fields.BaseAnnDataField.validate_field")(adata)                             | Validates whether an AnnData/MuData object is compatible with this field definition.                                                                                         |
| [`view_state_registry`](#scvi.data.fields.BaseAnnDataField.view_state_registry "scvi.data.fields.BaseAnnDataField.view_state_registry")(state_registry)     | Returns a [`rich.table.Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") summarizing a state registry produced by this field. |

## Attributes

BaseAnnDataField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L29-L32)
The key of the data field within the relevant AnnData attribute.

<!-- -->

BaseAnnDataField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L24-L27)
The name of the AnnData attribute where the data is stored.

<!-- -->

BaseAnnDataField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L39-L47)
Returns True if the field is empty as a function of its kwargs.

A field can be empty if it is composed of a collection of variables, and for a given instance of a model, the collection is empty. If empty, the field will be omitted from the registry, but included in the summary stats dictionary.

<!-- -->

BaseAnnDataField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

BaseAnnDataField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L19-L22)
The key that is referenced by models via a data loader.

## Methods

BaseAnnDataField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

BaseAnnDataField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

abstractmethod BaseAnnDataField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L91-L107)
Returns a dictionary comprising of summary statistics relevant to the field.

Parameters:
**state_registry** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
Dictionary returned by [`register_field()`](#scvi.data.fields.BaseAnnDataField.register_field "scvi.data.fields.BaseAnnDataField.register_field"). Summary stats should always be a function of information stored in this dictionary.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

Returns:
summary_stats_dict The dictionary is of the form {summary_stat_name: summary_stat_value}. This mapping is then combined with the mappings of other fields to make up the summary stats mapping.

<!-- -->

abstractmethod BaseAnnDataField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L53-L64)
Sets up the AnnData/MuData object and creates a mapping for scvi-tools models to use.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

Returns:
dict A dictionary containing any additional state required for scvi-tools models not stored directly on the AnnData/MuData object.

<!-- -->

abstractmethod BaseAnnDataField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L66-L89)
Takes an existing setup dictionary and transfers the same setup to the target AnnData.

Used when one is running a pretrained model on a new AnnData object, which requires the mapping from the original data to be applied to the new AnnData object.

Parameters:
**state_registry** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
state_registry dictionary created after registering an AnnData using an [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object.

**adata_target** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
AnnData/MuData object that is being registered.

**\*\*kwargs**
Keyword arguments to modify transfer behavior.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

Returns:
dict A dictionary containing any additional state required for scvi-tools models not stored directly on the AnnData object.

<!-- -->

abstractmethod BaseAnnDataField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L49-L51)
Validates whether an AnnData/MuData object is compatible with this field definition.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

abstractmethod BaseAnnDataField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L109-L123)
Returns a [`rich.table.Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") summarizing a state registry produced by this field.

Parameters:
**state_registry** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")
Dictionary returned by [`register_field()`](#scvi.data.fields.BaseAnnDataField.register_field "scvi.data.fields.BaseAnnDataField.register_field"). Printed summary should always be a function of information stored in this dictionary.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
state_registry_summary Optional [`rich.table.Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") summarizing the `state_registry`.
