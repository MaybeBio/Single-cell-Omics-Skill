# anndata.AnnData.__setitem__

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.__setitem__.html

# anndata.AnnData.\_\_setitem\_\_

AnnData.\_\_setitem\_\_(*index*, *value*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1141-L1177)  
Set an array or element using an accessor.

Parameters:  
**index** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") \| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")  
One of

- an [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef"), assigning into the referenced 1D or 2D array, e.g. `adata[A.obs["cell-type"]] = ...` or `adata[A.layers["counts"][:, "gene-1"]] = ...`;

- a [reference accessor](https://anndata.scverse.org/en/stable/accessors.html#term-reference-accessor), replacing the full element (see [`set()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.set "anndata.acc.RefAcc.set")), e.g. `adata[A.obs] = ...` or `adata[A.obsm["pca"]] = ...`;

- an [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc"), replacing the nested AnnData object it is cast from, e.g. `adata[A.uns["nested"].AD] = ...`.

**value** [`object`](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")  
The value to assign.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
