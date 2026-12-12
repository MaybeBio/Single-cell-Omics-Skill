# scanpy.metrics.modularity

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.metrics.modularity.html

scanpy.metrics.modularity(*adata_or_connectivities*, */*, *labels='leiden'*, *\**, *use=None*, *is_directed=None*, *mode='calculate'*, *neighbors_key=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/metrics/_metrics.py#L131-L188)  
Compute the modularity of a graph given its connectivities and labels.

Overloads:  
- **connectivities** ([`AnyArrayLike`](https://pandas.pydata.org/pandas-docs/stable/reference/aliases.html#pandas.api.typing.aliases.AnyArrayLike "(in pandas v3.1)") \| [`spmatrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.spmatrix.html#scipy.sparse.spmatrix "(in SciPy v1.18.0)") \| [`sparray`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray "(in SciPy v1.18.0)")), /, **labels** ([`AnyArrayLike`](https://pandas.pydata.org/pandas-docs/stable/reference/aliases.html#pandas.api.typing.aliases.AnyArrayLike "(in pandas v3.1)")), \*, **is_directed** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")) → [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")

- **adata** ([`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")), /, **labels** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`AnyArrayLike`](https://pandas.pydata.org/pandas-docs/stable/reference/aliases.html#pandas.api.typing.aliases.AnyArrayLike "(in pandas v3.1)")) = `'leiden'`, \*, **use** ([`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None`, **mode** ([`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'calculate'`, `'update'`, `'retrieve'`\]) = `'calculate'`, **neighbors_key** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")) = `None` → [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")

Parameters:  
**adata_or_connectivities** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`AnyArrayLike`](https://pandas.pydata.org/pandas-docs/stable/reference/aliases.html#pandas.api.typing.aliases.AnyArrayLike "(in pandas v3.1)") \| [`spmatrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.spmatrix.html#scipy.sparse.spmatrix "(in SciPy v1.18.0)") \| [`sparray`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray "(in SciPy v1.18.0)")  
The AnnData object containing the data or a weighted adjacency matrix representing the graph.

**labels** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`AnyArrayLike`](https://pandas.pydata.org/pandas-docs/stable/reference/aliases.html#pandas.api.typing.aliases.AnyArrayLike "(in pandas v3.1)") (default: `'leiden'`)  
Cluster labels for each node in the graph. When `AnnData` is provided, this can be the key in `adata.obs` that contains the clustering labels and defaults to `"leiden"`.

**use** [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The neighborhood graph (connectivities) to use, e.g. `A.obsp['k']` after `sc.pp.neighbors(adata, out=A.obsp['k'])`, or any other graph. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsp.k'`. If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), the one [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") wrote by default. Only used when `AnnData` is provided.

**is_directed** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Whether the connectivities are directed or undirected. Always `False` if `AnnData` is provided, as connectivities are derived from (symmetric) neighbors.

**mode** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'calculate'`, `'update'`, `'retrieve'`\] (default: `'calculate'`)  
When `AnnData` is provided, this controls if the stored modularity is retrieved, or if we should calculate it (and optionally update it in `adata.uns[labels]`).

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead, e.g. `use=A.obsp['k_connectivities']` for `neighbors_key='k'`.

When `AnnData` is provided, the key in `adata.uns` naming the connectivities.

Returns:  
The modularity of the graph based on the provided clustering.
