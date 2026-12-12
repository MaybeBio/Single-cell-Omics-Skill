# anndata.settings

> Source: https://anndata.scverse.org/en/stable/generated/anndata.settings.html

anndata.settings = Settings(remove_unused_categories=True, check_uniqueness=True, allow_write_nullable_strings=None, use_sparse_array_on_read=False, min_rows_for_chunked_h5_copy=1000, disallow_forward_slash_in_h5ad=True, write_csr_csc_indices_with_min_possible_dtype=False, auto_shard_zarr_v3=True, restrict_index_types=True)  
Allows users to customize settings for the `anndata` package.

Settings here will generally be for advanced use-cases and should be used with caution.

For setting an option use [`override()`](https://anndata.scverse.org/en/stable/generated/anndata.settings.override.html#anndata.settings.override "anndata.settings.override") (local) or set the attributes directly (global) e.g., `anndata.settings.my_setting = foo`. For assignment by environment variable, use the variable name in all caps with `ANNDATA_` as the prefix before import of `anndata`.

The following options are available:

settings.remove_unused_categories: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True  
Whether or not to remove unused categories with [`Categorical`](https://pandas.pydata.org/docs/reference/api/pandas.Categorical.html#pandas.Categorical "(in pandas v3.1)").

settings.check_uniqueness: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True  
Whether or not to check uniqueness of the `obs` indices on `__init__` of [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData").

settings.allow_write_nullable_strings: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None  
Whether or not to allow writing of `pd.arrays.[Arrow]StringArray`. When set to `None`, it will be inferred from `pd.options.future.infer_string`. When set to `False` explicitly, we will try writing `string` arrays in the old, non-nullable format.

settings.use_sparse_array_on_read: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False  
Whether or not to use [`scipy.sparse.sparray`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray "(in SciPy v1.18.0)") as the default class when reading in data

settings.min_rows_for_chunked_h5_copy: [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") = 1000  
Minimum number of rows at a time to copy when writing out an H5 Dataset to a new location

settings.disallow_forward_slash_in_h5ad: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True  
Whether or not to disallow the `/` character in keys for h5ad files

settings.write_csr_csc_indices_with_min_possible_dtype: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = False  
Write a csr or csc matrix with the minimum possible data type for `indices`, always unsigned integer.

settings.auto_shard_zarr_v3: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = True  
Whether or not to use zarr’s auto computation of sharding for v3. For v2 this setting will be ignored. The setting will apply to all calls to anndata’s writing mechanism (write_zarr / write_elem) and will **not** override any user-defined kwargs for shards.

settings.restrict_index_types: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True  
Whether to force coercion to a string index upon declaration of the `AnnData` object or setting `obs`/`var`. “Setting this to `False` will e.g. also allow `MultiIndex` indexes upon declaration/setting. “Only integer indices i.e., those caught by [`pandas.api.types.is_integer_dtype()`](https://pandas.pydata.org/docs/reference/api/pandas.api.types.is_integer_dtype.html#pandas.api.types.is_integer_dtype "(in pandas v3.1)") will always be converted to strings.
