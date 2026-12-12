# anndata.settings.override

> Source: https://anndata.scverse.org/en/stable/generated/anndata.settings.override.html

settings.override(***, *remove_unused_categories=&lt;nochange&gt;*, *check_uniqueness=&lt;nochange&gt;*, *allow_write_nullable_strings=&lt;nochange&gt;*, *use_sparse_array_on_read=&lt;nochange&gt;*, *min_rows_for_chunked_h5_copy=&lt;nochange&gt;*, *disallow_forward_slash_in_h5ad=&lt;nochange&gt;*, *write_csr_csc_indices_with_min_possible_dtype=&lt;nochange&gt;*, *auto_shard_zarr_v3=&lt;nochange&gt;*, *restrict_index_types=&lt;nochange&gt;*)

Provides local override via keyword arguments as a context manager.

Parameters:**remove_unused_categories**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether or not to remove unused categories with [`Categorical`](https://pandas.pydata.org/docs/reference/api/pandas.Categorical.html#pandas.Categorical).

**check_uniqueness**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether or not to check uniqueness of the `obs` indices on `__init__` of [`AnnData`](https://anndata.scverse.org/generated/anndata.AnnData.html#anndata.AnnData).

**allow_write_nullable_strings**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Whether or not to allow writing of `pd.arrays.[Arrow]StringArray`. When set to `None`, it will be inferred from `pd.options.future.infer_string`. When set to `False` explicitly, we will try writing `string` arrays in the old, non-nullable format.

**use_sparse_array_on_read**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether or not to use [`scipy.sparse.sparray`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray) as the default class when reading in data

**min_rows_for_chunked_h5_copy**[`int`](https://docs.python.org/3/builtins/functions.html#int)

Minimum number of rows at a time to copy when writing out an H5 Dataset to a new location

**disallow_forward_slash_in_h5ad**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether or not to disallow the `/` character in keys for h5ad files

**write_csr_csc_indices_with_min_possible_dtype**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Write a csr or csc matrix with the minimum possible data type for `indices`, always unsigned integer.

**auto_shard_zarr_v3**[`bool`](https://docs.python.org/3/builtins/functions.html#bool) | [`None`](https://docs.python.org/3/builtins/constants.html#None)

Whether or not to use zarr’s auto computation of sharding for v3. For v2 this setting will be ignored. The setting will apply to all calls to anndata’s writing mechanism (write_zarr / write_elem) and will **not** override any user-defined kwargs for shards.

**restrict_index_types**[`bool`](https://docs.python.org/3/builtins/functions.html#bool)

Whether to force coercion to a string index upon declaration of the `AnnData` object or setting `obs`/`var`. “Setting this to `False` will e.g. also allow `MultiIndex` indexes upon declaration/setting. “Only integer indices i.e., those caught by [`pandas.api.types.is_integer_dtype()`](https://pandas.pydata.org/docs/reference/api/pandas.api.types.is_integer_dtype.html#pandas.api.types.is_integer_dtype) will always be converted to strings.

Return type:

[`AbstractContextManager`](https://docs.python.org/3/library/contextlib.html#contextlib.AbstractContextManager)[[`None`](https://docs.python.org/3/builtins/constants.html#None)]
