# anndata.AnnData.write_h5ad

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.write_h5ad.html

AnnData.write_h5ad(*filename=None*, *\**, *convert_strings_to_categoricals=True*, *compression=None*, *compression_opts=None*, *as_dense=()*, *use=None*, *compat=WriteCompat.V0_13*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1757-L1866)  
Write `.h5ad`-formatted hdf5 file.

Note

Setting compression to `'gzip'` can save disk space but will slow down writing and subsequent reading. Prior to v0.6.16, this was the default for parameter `compression`.

Generally, if you have sparse data that are stored as a dense matrix, you can dramatically improve performance and reduce disk space by converting to a [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)"):

    from scipy.sparse import csr_matrix
    adata.X = csr_matrix(adata.X)

Parameters:  
**filename** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Filename of data file. Defaults to backing file.

**convert_strings_to_categoricals** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
Convert string columns to categorical.

**compression** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'gzip'`, `'lzf'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
For \[`lzf`, `gzip`\], see the h5py [Filter pipeline](https://docs.h5py.org/en/latest/high/dataset.html#dataset-compression "(in h5py v3.17)").

Alternative compression filters such as `zstd` can be passed from the [hdf5plugin](https://hdf5plugin.readthedocs.io/en/latest/usage.html "(in hdf5plugin)") library. Experimental.

Usage example:

    import hdf5plugin
    adata.write_h5ad(
        filename,
        compression=hdf5plugin.FILTERS["zstd"]
    )

Note

Datasets written with hdf5plugin-provided compressors cannot be opened without first loading the hdf5plugin library using `import hdf5plugin`. When using alternative compression filters such as `zstd`, consider writing to `zarr` format instead of `h5ad`, as the `zarr` library provides a more transparent compression pipeline.

**compression_opts** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`object`](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")  
For \[`lzf`, `gzip`\], see the h5py [Filter pipeline](https://docs.h5py.org/en/latest/high/dataset.html#dataset-compression "(in h5py v3.17)").

Alternative compression filters such as `zstd` can be configured using helpers from the [hdf5plugin](https://hdf5plugin.readthedocs.io/en/latest/usage.html "(in hdf5plugin)") library. Experimental.

Usage example (setting `zstd` compression level to 5):

    import hdf5plugin
    adata.write_h5ad(
        filename,
        compression=hdf5plugin.FILTERS["zstd"],
        compression_opts=hdf5plugin.Zstd(clevel=5).filter_options
    )

**as_dense** [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]  
Sparse arrays in AnnData object to write as dense. Currently only supports `X` and `raw/X`.

**use** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") \| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") \| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Only write the element(s) referenced by this accessor (or list of accessors) into an existing AnnData store, e.g. `A.obs["a"]` (a single column, updating the column order), `A.obs`, `A.X`, `A.layers["counts"]`, `A.layers`, `A.obsm["pca"]`, `A.obsp`, or a nested AnnData object like `A.uns["n"].AD`. Lists such as `[A.X, *A.obs[["a", "b"]]]` are written together after validating all entries.

**compat** [`WriteCompat`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat "anndata._write_compat.WriteCompat") \| [`WriteCompatStr`](https://anndata.scverse.org/en/stable/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr "anndata.types.WriteCompatStr") \| [`WriteFeatures`](https://anndata.scverse.org/en/stable/generated/anndata.WriteFeatures.html#anndata.WriteFeatures "anndata._write_compat.WriteFeatures")  
Which anndata version’s write behavior to target, see [`WriteCompat`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat "anndata.WriteCompat").
