# scanpy.get.var_df

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.get.var_df.html

scanpy.get.var_df(*adata*, *keys=()*, *varm_keys=()*, *\**, *use=None*, *layer=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/get/get.py#L340-L412)  
Return values for observations in adata.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
AnnData object to get values from.

**keys** [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] (default: `()`)  
Keys from either `.obs_names`, or `.var.columns`.

**varm_keys** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\]\] (default: `()`)  
Tuples of `(key from varm, column index of varm[key])`.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Which layer of `adata` to use as expression values, e.g. `A.layers['counts']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'layers.counts'`.

**layer** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

A key of [`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), i.e. `layer='k'` is `use=A.layers['k']`.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
A dataframe with `adata.var_names` as index, and values specified by `keys` and `varm_keys`.
