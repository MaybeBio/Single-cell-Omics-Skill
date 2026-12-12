# anndata.AnnData.__contains__

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.__contains__.html

# anndata.AnnData.\_\_contains\_\_

AnnData.\_\_contains\_\_(*key*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1712-L1734)  
Check if array is in AnnData via its path as an accessor.

When passed a [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc"), it will check if the referenced map has any entries, e.g. `A.obsm in adata` will return `True` if `adata.obsm` is not empty.

Parameters:  
**key** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") \| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")  
An accessor pointing to an array that might or might not be in `self`.

Return type:  
[`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")
