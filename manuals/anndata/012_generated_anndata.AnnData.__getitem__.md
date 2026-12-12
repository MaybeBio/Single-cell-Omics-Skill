# anndata.AnnData.__getitem__

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.__getitem__.html

# anndata.AnnData.\_\_getitem\_\_

AnnData.\_\_getitem\_\_(*index*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1096-L1139)  
Slice AnnData object or retrieve an array using an accessor.

Overloads:  
- **index** ([`DFAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.DFAcc.html#anndata.acc.DFAcc "anndata.acc.DFAcc")) → [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`Dataset2D`](https://anndata.scverse.org/en/stable/generated/anndata.experimental.backed.Dataset2D.html#anndata.experimental.backed.Dataset2D "anndata._core.xarray.Dataset2D")

- **index** ([`ItemAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.ItemAcc.html#anndata.acc.ItemAcc "anndata.acc.ItemAcc")) → [`object`](https://docs.python.org/3/builtins/functions.html#object "(in Python v3.15)")

- **index** ([`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "anndata.acc.LayerAcc") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "anndata.acc.MultiAcc") \| [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "anndata.acc.GraphAcc")) → [`AlignedArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.AlignedArray "anndata.typing.AlignedArray")

- **index** ([`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef")) → [`InMemoryArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray") \| [`ExtensionArray`](https://pandas.pydata.org/docs/reference/api/pandas.api.extensions.ExtensionArray.html#pandas.api.extensions.ExtensionArray "(in pandas v3.1)") \| [`Variable`](https://docs.xarray.dev/en/stable/generated/xarray.Variable.html#xarray.Variable "(in xarray v2026.12.0)")

- **index** ([`Index`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.Index "anndata.typing.Index") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")) → [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData")

Parameters:  
**index** [`Index`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.Index "anndata.typing.Index") \| [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef") \| [`RefAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc "anndata.acc.RefAcc") \| [`MapAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MapAcc.html#anndata.acc.MapAcc "anndata.acc.MapAcc") \| [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc")  
One of

- an [`Index`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.Index "anndata.typing.Index") along observations and variables, returning a view of the sliced object, e.g. `adata[:, ["gene-1", "gene-2"]]`;

- an [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "anndata.acc.AdRef"), returning the referenced 1D or 2D array, e.g. `adata[A.obs["cell-type"]]` or `adata[A.layers["counts"][:, "gene-1"]]`;

- a [reference accessor](https://anndata.scverse.org/en/stable/accessors.html#term-reference-accessor), returning the full element (see [`get()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.RefAcc.html#anndata.acc.RefAcc.get "anndata.acc.RefAcc.get")), e.g. `adata[A.obs]` or `adata[A.obsm["pca"]]`;

- an [`AdAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc "anndata.acc.AdAcc"), returning the nested AnnData object it is cast from, e.g. `adata[A.uns["nested"].AD]`.

Mapping accessors like `A.obsm` raise an [`IndexError`](https://docs.python.org/3/builtins/exceptions.html#IndexError "(in Python v3.15)"), as they don’t refer to an array.
