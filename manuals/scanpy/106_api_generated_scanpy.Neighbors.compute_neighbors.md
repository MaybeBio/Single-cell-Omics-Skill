# scanpy.Neighbors.compute_neighbors

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.Neighbors.compute_neighbors.html

Neighbors.compute_neighbors(*n_neighbors=30*, *n_pcs=None*, *\**, *use=None*, *use_rep=None*, *knn=True*, *method='umap'*, *transformer=None*, *metric='euclidean'*, *metric_kwds=mappingproxy({})*, *rng=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/neighbors/__init__.py#L573-L678)  
Compute distances and connectivities of neighbors.

Parameters:  
**n_neighbors** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
Use this number of nearest neighbors.

**n_pcs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use this many PCs. If `n_pcs==0` use `.X` if `use is None`.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use the indicated representation: a [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") (e.g. `A.X`, `A.layers[...]`) or [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") (e.g. `A.obsm[...]`). [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsm.pca'`.

If `None`, the representation is chosen automatically: For `.n_vars` \< [`N_PCS`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.N_PCS "scanpy.settings.N_PCS") (default: 50), `.X` is used, otherwise the PCA representation (`.obsm['X_pca']`, or `.obsm['pca']` if it was computed under [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")). If it is not present, it’s computed with default parameters or `n_pcs` if present.

**use_rep** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

`'X'` or a key of [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), i.e. `use_rep='k'` is `use=A.obsm['k']` and `use_rep='X'` is `use=A.X`.

**knn** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Restrict result to `n_neighbors` nearest neighbors.

**method** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'umap'`, `'gauss'`, `'jaccard'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'umap'`)  
See [`scanpy.pp.neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors"). If `None`, skip calculating connectivities.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Writes sparse graph attributes `.distances` and, if `method` is not `None`, `.connectivities`.
