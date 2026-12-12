# anndata.AnnData.write_zarr

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.write_zarr.html

AnnData.write_zarr(*store*, *\**, *chunks=None*, *convert_strings_to_categoricals=True*, *consolidate_metadata=True*, *use=None*, *compat=WriteCompat.V0_13*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1916-L1970)  
Write a hierarchical Zarr array store.

Parameters:  
**store** [`StoreLike`](https://zarr.readthedocs.io/en/stable/api/zarr/storage/#zarr.storage.StoreLike "(in zarr-python v0.0.0)")  
The filename, a [`MutableMapping`](https://docs.python.org/3/library/typing.html#typing.MutableMapping "(in Python v3.15)"), or a Zarr storage class.

**chunks** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`...`](https://docs.python.org/3/builtins/constants.html#Ellipsis "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Chunk shape.

**convert_strings_to_categoricals** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
Convert string columns to categorical.

**consolidate_metadata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
Whether to consolidate the metadata of the store after writing.

**use** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") \| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") \| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Only write the element(s) referenced by this accessor (or list of accessors) into an existing AnnData store, e.g. `A.obs["a"]` (a single column, updating the column order), `A.obs`, `A.X`, `A.layers["counts"]`, `A.layers`, `A.obsm["pca"]`, `A.obsp`, or a nested AnnData object like `A.uns["n"].AD`. Lists such as `[A.X, *A.obs[["a", "b"]]]` are written together after validating all entries.

**compat** [`WriteCompat`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat "anndata._write_compat.WriteCompat") \| [`WriteCompatStr`](https://anndata.scverse.org/en/stable/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr "anndata.types.WriteCompatStr") \| [`WriteFeatures`](https://anndata.scverse.org/en/stable/generated/anndata.WriteFeatures.html#anndata.WriteFeatures "anndata._write_compat.WriteFeatures")  
Which anndata version’s write behavior to target, see [`WriteCompat`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat "anndata.WriteCompat").
