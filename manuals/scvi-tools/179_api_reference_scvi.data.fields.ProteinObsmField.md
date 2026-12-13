# scvi.data.fields.ProteinObsmField

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.ProteinObsmField.html

# scvi.data.fields.ProteinObsmField

class scvi.data.fields.ProteinObsmField(*\*base_field_args*, *use_batch_mask=True*, *batch_field=None*, *\*\*base_field_kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_protein.py#L95-L121)
An AnnDataField for an protein data stored in an .obsm field of an AnnData object.

For usage with the TotalVI model. Computes an additional mask which indicates where batches are missing protein data.

Parameters:
**registry_key**
Key to register field under in data registry.

**obsm_key**
Key to access the field in the AnnData .obsm mapping.

**use_batch_mask** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, computes a batch mask over the data for missing protein data. Requires `batch_key` to be not None.

**batch_key**
Key corresponding to the .obs field where batch indices are stored. Used for computing a batch mask over the data for missing protein data.

**colnames_uns_key**
Key to access column names corresponding to each column of the .obsm field in the AnnData .uns mapping. Only used when .obsm data is a np.ndarray, not a pd.DataFrame.

**is_count_data**
If True, checks if the data are counts during validation.

**correct_data_format**
If True, checks and corrects that the AnnData field is C_CONTIGUOUS and csr if it is dense numpy or sparse respectively.

## Attributes table

|                                                                                                                                      |                                                                       |
|--------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`COLUMN_NAMES_KEY`](#scvi.data.fields.ProteinObsmField.COLUMN_NAMES_KEY "scvi.data.fields.ProteinObsmField.COLUMN_NAMES_KEY")       |                                                                       |
| [`PROTEIN_BATCH_MASK`](#scvi.data.fields.ProteinObsmField.PROTEIN_BATCH_MASK "scvi.data.fields.ProteinObsmField.PROTEIN_BATCH_MASK") |                                                                       |
| [`attr_key`](#scvi.data.fields.ProteinObsmField.attr_key "scvi.data.fields.ProteinObsmField.attr_key")                               | The key of the data field within the relevant AnnData attribute.      |
| [`attr_name`](#scvi.data.fields.ProteinObsmField.attr_name "scvi.data.fields.ProteinObsmField.attr_name")                            | The name of the AnnData attribute where the data is stored.           |
| [`is_empty`](#scvi.data.fields.ProteinObsmField.is_empty "scvi.data.fields.ProteinObsmField.is_empty")                               | Returns True if the field is empty as a function of its kwargs.       |
| [`mod_key`](#scvi.data.fields.ProteinObsmField.mod_key "scvi.data.fields.ProteinObsmField.mod_key")                                  | The modality key of the data field within the MuData (if applicable). |
| [`registry_key`](#scvi.data.fields.ProteinObsmField.registry_key "scvi.data.fields.ProteinObsmField.registry_key")                   | The key that is referenced by models via a data loader.               |

## Methods table

|                                                                                                                                                             |                                                                            |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`get_data_registry`](#scvi.data.fields.ProteinObsmField.get_data_registry "scvi.data.fields.ProteinObsmField.get_data_registry")()                         | Returns a nested dictionary which describes the mapping to the data field. |
| [`get_field_data`](#scvi.data.fields.ProteinObsmField.get_field_data "scvi.data.fields.ProteinObsmField.get_field_data")(adata)                             | Returns the requested data as determined by the field.                     |
| [`get_summary_stats`](#scvi.data.fields.ProteinObsmField.get_summary_stats "scvi.data.fields.ProteinObsmField.get_summary_stats")(state_registry)           | Get summary stats.                                                         |
| [`register_field`](#scvi.data.fields.ProteinObsmField.register_field "scvi.data.fields.ProteinObsmField.register_field")(adata)                             | Register the field.                                                        |
| [`transfer_field`](#scvi.data.fields.ProteinObsmField.transfer_field "scvi.data.fields.ProteinObsmField.transfer_field")(state_registry, adata_target, ...) | Transfer the field.                                                        |
| [`validate_field`](#scvi.data.fields.ProteinObsmField.validate_field "scvi.data.fields.ProteinObsmField.validate_field")(adata)                             | Validate the field.                                                        |
| [`view_state_registry`](#scvi.data.fields.ProteinObsmField.view_state_registry "scvi.data.fields.ProteinObsmField.view_state_registry")(state_registry)     | View the state registry.                                                   |

## Attributes

ProteinObsmField.COLUMN_NAMES_KEY = 'column_names'

<!-- -->

ProteinObsmField.PROTEIN_BATCH_MASK = 'protein_batch_mask'

<!-- -->

ProteinObsmField.attr_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L96-L98)

<!-- -->

ProteinObsmField.attr_name[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L40-L42)

<!-- -->

ProteinObsmField.is_empty[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L100-L102)

<!-- -->

ProteinObsmField.mod_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L34-L37)
The modality key of the data field within the MuData (if applicable).

<!-- -->

ProteinObsmField.registry_key[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L36-L38)

## Methods

ProteinObsmField.get_data_registry()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L131-L147)
Returns a nested dictionary which describes the mapping to the data field.

The dictionary is of the form {“mod_key”: mod_key, “attr_name”: attr_name, “attr_key”: attr_key}. This mapping is then combined with the mappings of other fields to make up the data registry.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ProteinObsmField.get_field_data(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_base_field.py#L125-L129)
Returns the requested data as determined by the field.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

ProteinObsmField.get_summary_stats(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L173-L176)
Get summary stats.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ProteinObsmField.register_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_protein.py#L74-L83)
Register the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ProteinObsmField.transfer_field(*state_registry*, *adata_target*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_protein.py#L85-L92)
Transfer the field.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")

<!-- -->

ProteinObsmField.validate_field(*adata*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L104-L118)
Validate the field.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

ProteinObsmField.view_state_registry(*state_registry*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_arraylike_field.py#L178-L180)
View the state registry.

Return type:
[`Table`](https://rich.readthedocs.io/en/stable/reference/table.html#rich.table.Table "(in Rich)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
