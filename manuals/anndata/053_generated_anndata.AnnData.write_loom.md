# anndata.AnnData.write_loom

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.write_loom.html

AnnData.write_loom(*filename*, *\**, *write_obsm_varm=False*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1893-L1914)  
Write `.loom`-formatted hdf5 file.

Deprecated: The method write_loom is deprecated and will be removed in the future. Deprecated in favor of other formats, e.g. \`write_h5ad\`. Loom isn’t well-maintained and supports only a subset of anndata features.

Deprecated since version 0.13: Deprecated in favor of other formats, e.g. `write_h5ad`. Loom isn’t well-maintained and supports only a subset of anndata features.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The filename.
