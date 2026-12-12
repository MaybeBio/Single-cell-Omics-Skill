# anndata.AnnData.unwriteable

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.unwriteable.html

AnnData.unwriteable(*\**, *store_type=None*, *compat=WriteCompat.V0_13*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1585-L1686)  
Whether or not an `AnnData` object can be written to disk for a given store type.

Parameters:  
**store_type** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'h5'`, `'zarr'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Which backing store - `None` indicates that it can be writeable to either.

**compat** [`WriteCompat`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat "anndata._write_compat.WriteCompat") \| [`WriteCompatStr`](https://anndata.scverse.org/en/stable/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr "anndata.types.WriteCompatStr") \| [`WriteFeatures`](https://anndata.scverse.org/en/stable/generated/anndata.WriteFeatures.html#anndata.WriteFeatures "anndata._write_compat.WriteFeatures")  
Which anndata python package version’s write behavior to check against, see [`WriteCompat`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat "anndata.WriteCompat").

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

Returns:  
Whether or not this object is writeable. While the return type may change to include richer output about which elements cannot be written, this new type’s evaluation as a boolean will not change from the current behavior i.e., `bool(adata.unwriteable())` will always evaluate the same.
