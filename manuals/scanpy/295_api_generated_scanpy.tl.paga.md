# scanpy.tl.paga

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.paga.html

scanpy.tl.paga(*adata*, *groups=None*, *\**, *use_rna_velocity=False*, *model='v1.2'*, *use=None*, *out=False*, *neighbors_key=None*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_paga.py#L30-L195)  
Map out the coarse-grained connectivity structures of complex manifolds \[[Wolf *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id79 "F. Alexander Wolf, Fiona K. Hamey, Mireya Plass, Jordi Solana, Joakim S. Dahlin, Berthold Göttgens, Nikolaus Rajewsky, Lukas Simon, and Fabian J. Theis. Paga: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. Genome Biology, mar 2019. URL: https://doi.org/10.1186/s13059-019-1663-x, doi:10.1186/s13059-019-1663-x.")\].

By quantifying the connectivity of partitions (groups, clusters) of the single-cell graph, partition-based graph abstraction (PAGA) generates a much simpler abstracted graph (*PAGA graph*) of partitions, in which edge weights represent confidence in the presence of connections. By thresholding this confidence in [`paga()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga.html#scanpy.pl.paga "scanpy.pl.paga"), a much simpler representation of the manifold data is obtained, which is nonetheless faithful to the topology of the manifold.

The confidence should be interpreted as the ratio of the actual versus the expected value of connections under the null model of randomly connecting partitions. We do not provide a p-value as this null model does not precisely capture what one would consider “connected” in real data, hence it strongly overestimates the expected value. See an extensive discussion of this in Wolf *et al.* \[[2019](https://scanpy.scverse.org/en/stable/references.html#id79 "F. Alexander Wolf, Fiona K. Hamey, Mireya Plass, Jordi Solana, Joakim S. Dahlin, Berthold Göttgens, Nikolaus Rajewsky, Lukas Simon, and Fabian J. Theis. Paga: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. Genome Biology, mar 2019. URL: https://doi.org/10.1186/s13059-019-1663-x, doi:10.1186/s13059-019-1663-x.")\].

Note

Note that you can use the result of [`paga()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga.html#scanpy.pl.paga "scanpy.pl.paga") in [`umap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.umap.html#scanpy.tl.umap "scanpy.tl.umap") and [`draw_graph()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.draw_graph.html#scanpy.tl.draw_graph "scanpy.tl.draw_graph") via `init_pos='paga'` to get single-cell embeddings that are typically more faithful to the global topology.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
An annotated data matrix.

**groups** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Key for categorical in `adata.obs`. You can pass your predefined groups by choosing any categorical annotation of observations. Default: The first present key of `'leiden'` or `'louvain'`. Given by a reference like `A.obs['leiden']`, or by column name ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d with [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")).

**use_rna_velocity** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Use RNA velocity to orient edges in the abstracted graph and estimate transitions. Requires that `adata.uns` contains a directed single-cell graph with key `['velocity_graph']`. This feature might be subject to change in the future.

**model** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'v1.2'`, `'v1.0'`\] (default: `'v1.2'`)  
The PAGA connectivity model.

**use** [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The neighborhood graph (connectivities) to use, e.g. `A.obsp['k']` after `sc.pp.neighbors(adata, out=A.obsp['k'])`, or any other graph. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsp.k'`. If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), the one [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") wrote by default. Distances and parameters are used from where [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") stored them alongside it, if they exist.

**out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the abstracted graph. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the abstracted graph is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to `.uns['paga']` (and the group sizes to `.uns[f'{groups}_sizes']`).

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead, e.g. `use=A.obsp['k_connectivities']` for `neighbors_key='k'`.

If not specified, paga looks `.uns['neighbors']` for neighbors settings and `.obsp['connectivities']`, `.obsp['distances']` for connectivities and distances respectively (default storage places for `pp.neighbors`). If specified, paga looks `.uns[neighbors_key]` for neighbors settings and `.obsp[.uns[neighbors_key]['connectivities_key']]`, `.obsp[.uns[neighbors_key]['distances_key']]` for connectivities and distances respectively.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Copy `adata` before computation and return a copy. Otherwise, perform computation inplace and return `None`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the following as a [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)") if `out=True` (plus `'sizes'`, the group sizes, unless `use_rna_velocity`), else `None`. By default sets the following fields (see `out` for others):

`adata.uns['paga']['connectivities']`[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (dtype `float`)  
The full adjacency matrix of the abstracted graph, weights correspond to confidence in the connectivities of partitions. Unless `use_rna_velocity`.

`adata.uns['paga']['connectivities_tree']`[`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") (dtype `float`)  
The adjacency matrix of the tree-like subgraph that best explains the topology. Unless `use_rna_velocity`.

`adata.uns['paga']['transitions_confidence']`[`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") (dtype `float`)  
Confidence of transitions between groups, if `use_rna_velocity`.

`adata.uns['paga']['groups']`[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The `.obs` column `groups` refers to.

`adata.uns[f'{groups}_sizes']`[`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") (dtype `int`)  
The group sizes, unless `use_rna_velocity`.

Notes

Together with a random walk-based distance measure (e.g. [`scanpy.tl.dpt()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.dpt.html#scanpy.tl.dpt "scanpy.tl.dpt")) this generates a partial coordinatization of data useful for exploring and explaining its variation.

See also

[`pl.paga`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga.html#scanpy.pl.paga "scanpy.pl.paga"), [`pl.paga_path`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_path.html#scanpy.pl.paga_path "scanpy.pl.paga_path"), [`pl.paga_compare`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.paga_compare.html#scanpy.pl.paga_compare "scanpy.pl.paga_compare")
