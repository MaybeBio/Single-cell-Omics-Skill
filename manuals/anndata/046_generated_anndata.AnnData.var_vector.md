# anndata.AnnData.var_vector

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_vector.html

AnnData.var_vector(*k*, */*, *\**, *layer=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1450-L1479)  
Convenience function for returning a 1 dimensional ndarray of values from [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X"), [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "anndata.AnnData.layers")`[k]`, or [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "anndata.AnnData.obs").

Deprecated: The method var_vector is deprecated and will be removed in the future. Use anndata.acc.A instead of var_vector. E.g. \`vec = adata\[A.var\[‘foo’\]\]\` or \`vec = adata\[A.layers\[‘l’\]\[:, ‘bar’\]\]\`

Deprecated since version 0.13: Use anndata.acc.A instead of var_vector. E.g. `vec = adata[A.var['foo']]` or `vec = adata[A.layers['l'][:, 'bar']]`

Made for convenience, not performance. Intentionally permissive about arguments, for easy iterative use.

Parameters:  
**k** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Key to use. Should be in [`obs_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs_names.html#anndata.AnnData.obs_names "anndata.AnnData.obs_names") or [`var`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var.html#anndata.AnnData.var "anndata.AnnData.var")`.columns`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
What layer values should be returned from. If `None`, [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X") is used.

Return type:  
[`InMemoryArray`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.InMemoryArray "anndata.typing.InMemoryArray") \| [`ExtensionArray`](https://pandas.pydata.org/docs/reference/api/pandas.api.extensions.ExtensionArray.html#pandas.api.extensions.ExtensionArray "(in pandas v3.1)") \| [`Variable`](https://docs.xarray.dev/en/stable/generated/xarray.Variable.html#xarray.Variable "(in xarray v2026.12.0)")

Returns:  
A one dimensional ndarray, with values for each var in the same order as [`var_names`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.var_names.html#anndata.AnnData.var_names "anndata.AnnData.var_names").
