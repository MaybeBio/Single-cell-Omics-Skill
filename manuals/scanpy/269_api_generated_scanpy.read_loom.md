# scanpy.read_loom

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.read_loom.html

scanpy.read_loom(*filename*, *\**, *sparse=True*, *cleanup=False*, *X_name='spliced'*, *obs_names='CellID'*, *obsm_names=None*, *var_names='Gene'*, *varm_names=None*, *dtype='float32'*, *obsm_mapping=mappingproxy({})*, *varm_mapping=mappingproxy({})*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/anndata/_io/read.py#L179-L341)  
Read `.loom`-formatted hdf5 file.

Deprecated: The function read_loom is deprecated and will be removed in the future. Deprecated in favor of other formats, e.g. (\`write_h5ad\` and then) \`read_h5ad\`. Loom isn’t well-maintained and supports only a subset of anndata features.

Deprecated since version 0.13: Deprecated in favor of other formats, e.g. (`write_h5ad` and then) `read_h5ad`. Loom isn’t well-maintained and supports only a subset of anndata features.

This reads the whole file into memory.

Beware that you have to explicitly state when you want to read the file as sparse data.

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The filename.

**sparse** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Whether to read the data matrix as sparse.

**cleanup** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether to collapse all obs/var fields that only store one unique value into `.uns['loom-.']`.

**X_name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'spliced'`)  
Loompy key with which the data matrix [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "(in anndata v0.13.3.post0)") is initialized.

**obs_names** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'CellID'`)  
Loompy key where the observation/cell names are stored.

**obsm_mapping** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\] (default: `mappingproxy({})`)  
Loompy keys which will be constructed into observation matrices

**var_names** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'Gene'`)  
Loompy key where the variable/gene names are stored.

**varm_mapping** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\] (default: `mappingproxy({})`)  
Loompy keys which will be constructed into variable matrices

**\*\*kwargs** [`object`](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")  
Arguments to loompy.connect

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Example

    pbmc = anndata.io.read_loom(
        "pbmc.loom",
        sparse=True,
        X_name="lognorm",
        obs_names="cell_names",
        var_names="gene_names",
        obsm_mapping={
            "X_umap": ["umap_1", "umap_2"]
        }
    )
