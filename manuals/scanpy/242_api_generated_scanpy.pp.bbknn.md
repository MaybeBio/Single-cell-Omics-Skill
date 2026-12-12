# scanpy.pp.bbknn

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.bbknn.html

scanpy.pp.bbknn(*adata*, *neighbors_within_batch=3*, *n_pcs=None*, *\**, *batch='obs.batch'*, *use=None*, *transformer=None*, *metric='euclidean'*, *metric_kwds=mappingproxy({})*, *trim=None*, *rng=None*, *out=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/neighbors/_bbknn.py#L52-L254)  
Compute a batch balanced neighborhood graph of observations \[[Polański *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id56 "Krzysztof Polański, Matthew D Young, Zhichao Miao, Kerstin B Meyer, Sarah A Teichmann, and Jong-Eun Park. Bbknn: fast batch alignment of single cell transcriptomes. Bioinformatics, 36(3):964–965, aug 2019. URL: https://doi.org/10.1093/bioinformatics/btz625, doi:10.1093/bioinformatics/btz625.")\].

Batch balanced kNN alters the kNN procedure to identify each cell’s top neighbors in each batch separately instead of the entire cell pool with no accounting for batch. The nearest neighbors of each batch are then merged to create a final list of neighbors for the cell, which aligns batches in a quick and lightweight manner.

Use this as an alternative to [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors"): it writes the same fields, so all downstream steps (e.g. [`umap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.umap.html#scanpy.tl.umap "scanpy.tl.umap") or [`leiden()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.leiden.html#scanpy.tl.leiden "scanpy.tl.leiden")) work unchanged. This CPU implementation is based on the rapids-singlecell package.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ✅        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**neighbors_within_batch** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `3`)  
How many top neighbors to report for each batch. The total number of neighbors is this number times the number of batches, which then serves as the basis for the construction of a symmetrical matrix of connectivities.

**n_pcs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use this many PCs. If `n_pcs==0` use `.X` if `use is None`.

**batch** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'obs.batch'`)  
The annotation discriminating between the batches, e.g. `A.obs['batch']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obs.batch'`.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use the indicated representation: a [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") (e.g. `A.X`, `A.layers[...]`) or [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") (e.g. `A.obsm[...]`). [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsm.pca'`.

If `None`, the representation is chosen automatically: For `.n_vars` \< [`N_PCS`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.N_PCS "scanpy.settings.N_PCS") (default: 50), `.X` is used, otherwise the PCA representation (`.obsm['X_pca']`, or `.obsm['pca']` if it was computed under [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")). If it is not present, it’s computed with default parameters or `n_pcs` if present.

**transformer** `KnnTransformerLike` \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'pynndescent'`, `'sklearn'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
kNN search backend following the API of [`KNeighborsTransformer`](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsTransformer.html#sklearn.neighbors.KNeighborsTransformer "(in scikit-learn v1.9)"). One index is built per batch and queried with all observations, so its `n_neighbors` is ignored in favor of `neighbors_within_batch`. See [Using other kNN libraries in Scanpy](https://scanpy.scverse.org/en/stable/how-to/knn-transformers.html) for more details. Also accepts the following known options:

`None` (the default)  
Behavior depends on data size. For small data, we will calculate exact kNN, otherwise we use [`PyNNDescentTransformer`](https://pynndescent.readthedocs.io/en/latest/api.html#pynndescent.pynndescent_.PyNNDescentTransformer "(in pynndescent)")

`'pynndescent'`  
[`PyNNDescentTransformer`](https://pynndescent.readthedocs.io/en/latest/api.html#pynndescent.pynndescent_.PyNNDescentTransformer "(in pynndescent)")

**metric** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'cityblock'`, `'cosine'`, `'euclidean'`, `'l1'`, `'l2'`, `'manhattan'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'braycurtis'`, `'canberra'`, `'chebyshev'`, `'correlation'`, `'dice'`, `'hamming'`, `'jaccard'`, `'kulsinski'`, `'mahalanobis'`, `'minkowski'`, `'rogerstanimoto'`, `'russellrao'`, `'seuclidean'`, `'sokalmichener'`, `'sokalsneath'`, `'sqeuclidean'`, `'yule'`\] \| [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\], [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] (default: `'euclidean'`)  
A known metric’s name or a callable that returns a distance.

*ignored if* `transformer` *is an instance.*

**metric_kwds** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Options for the metric.

*ignored if* `transformer` *is an instance.*

**trim** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Trim each cell’s neighbors to these many top connectivities. May help with population independence and improve the tidiness of clustering. The lower the value, the more independent the individual populations, at the cost of a more conserved batch effect. If `None`, this is set to 10 times the total number of neighbors. Set to 0 to skip trimming.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

*ignored if* `transformer` *is an instance.*

**out** [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`NeighborsOut`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NeighborsOut.html#scanpy.pp.NeighborsOut "scanpy.neighbors._types.NeighborsOut") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the outputs. A single accessor writes `connectivities` to it and names the others after its key `k`: `k` in kinds of places no other output goes to, else `k_{name}`, e.g. `.obsp['k_distances']` next to `.obsp['k']`. Outputs that aren’t written by default stay unwritten. A mapping from output names to accessors writes only the outputs it names, each to a different place, e.g. `{'connectivities': A.obsp['conns']}`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. The [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entry is named after `connectivities`’s key, so a mapping has to include `connectivities`. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), they are returned as a [`NeighborsResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NeighborsResult.html#scanpy.pp.NeighborsResult "scanpy.pp.NeighborsResult") instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), they are written to their default locations. The outputs are:

`connectivities`  
The weighted adjacency matrix. By default written to `A.obsp['connectivities']`.

`distances`  
The distance matrix. By default written to `A.obsp['distances']`.

Return type:  
[`NeighborsResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NeighborsResult.html#scanpy.pp.NeighborsResult "scanpy.neighbors._types.NeighborsResult") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the outputs if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`adata.obsp['connectivities']`[`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") (dtype `float`)  
Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities.

`adata.obsp['distances']`[`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") (dtype `float`)  
Distance matrix of the batch balanced nearest neighbors search. Each row (cell) has `neighbors_within_batch` × `n_batches` - 1 non-zero entries: its nearest neighbors in each batch, excluding the cell itself.

`adata.uns['neighbors']`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")  
neighbors parameters, and the `.obsp` keys the matrices were written to.

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> adata.obs["batch"] = adata.obs["phase"]
    >>> sc.pp.bbknn(adata, batch="obs.batch")
    >>> sc.tl.umap(adata)

See also

[`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") [Using other kNN libraries in Scanpy](https://scanpy.scverse.org/en/stable/how-to/knn-transformers.html)
