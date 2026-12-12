# anndata.settings.reset

> Source: https://anndata.scverse.org/en/stable/generated/anndata.settings.reset.html

settings.reset(**names*)

Reset passed settings to their default values.

Can be used as a context manager to make the resets temporary. On `__enter__`, the context manager returns the settings that have been changed.

Parameters:**names**[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'remove_unused_categories'`, `'check_uniqueness'`, `'allow_write_nullable_strings'`, `'use_sparse_array_on_read'`, `'min_rows_for_chunked_h5_copy'`, `'disallow_forward_slash_in_h5ad'`, `'write_csr_csc_indices_with_min_possible_dtype'`, `'auto_shard_zarr_v3'`, `'restrict_index_types'`]

Names of settings to reset.

Return type:

[`AbstractContextManager`](https://docs.python.org/3/library/contextlib.html#contextlib.AbstractContextManager)[[`frozenset`](https://docs.python.org/3/builtins/stdtypes.html#frozenset)[[`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal)[`'remove_unused_categories'`, `'check_uniqueness'`, `'allow_write_nullable_strings'`, `'use_sparse_array_on_read'`, `'min_rows_for_chunked_h5_copy'`, `'disallow_forward_slash_in_h5ad'`, `'write_csr_csc_indices_with_min_possible_dtype'`, `'auto_shard_zarr_v3'`, `'restrict_index_types'`]]]
