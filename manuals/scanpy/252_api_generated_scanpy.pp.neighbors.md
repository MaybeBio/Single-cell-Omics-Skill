# scanpy.pp.neighbors

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html

scanpy.pp.neighbors(*adata*, *n_neighbors=15*, *n_pcs=None*, *\**, *distances=None*, *use=None*, *use_rep=None*, *knn=True*, *method='umap'*, *transformer=None*, *metric=None*, *metric_kwds=mappingproxy({})*, *rng=None*, *out=False*, *key_added=None*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/neighbors/__init__.py#L76-L304)  
Compute the nearest neighbors distance matrix and a neighborhood graph of observations \[[McInnes *et al.*, 2018](https://scanpy.scverse.org/en/stable/references.html#id45 "Leland McInnes, John Healy, and James Melville. Umap: uniform manifold approximation and projection for dimension reduction. 2018. URL: https://arxiv.org/abs/1802.03426, doi:10.48550/ARXIV.1802.03426.")\].

The computation proceeds in two independent stages. First, a k-nearest neighbor (kNN) search produces the distance matrix via the estimator passed as `transformer`. Second, connectivities are derived from the kNN search output by the kernel selected via `method`. The two stages are controlled by independent parameters: `transformer` selects the kNN search backend, `method` selects the connectivity kernel.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ✅        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**n_neighbors** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `15`)  
The size of local neighborhood (in terms of number of neighboring data points) used for manifold approximation. Larger values result in more global views of the manifold, while smaller values result in more local data being preserved. In general values should be in the range 2 to 100. If `knn` is `True`, number of nearest neighbors to be searched. If `knn` is `False`, a Gaussian kernel width is set to the distance of the `n_neighbors` neighbor.

*ignored if* `transformer` *is an instance.*

**n_pcs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use this many PCs. If `n_pcs==0` use `.X` if `use is None`.

**use** [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") \| [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Use the indicated representation: a [`LayerAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.LayerAcc.html#anndata.acc.LayerAcc "(in anndata v0.13.3.post0)") (e.g. `A.X`, `A.layers[...]`) or [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") (e.g. `A.obsm[...]`). [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsm.pca'`.

If `None`, the representation is chosen automatically: For `.n_vars` \< [`N_PCS`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.N_PCS "scanpy.settings.N_PCS") (default: 50), `.X` is used, otherwise the PCA representation (`.obsm['X_pca']`, or `.obsm['pca']` if it was computed under [`ScanpyV2Preview`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset.ScanpyV2Preview "scanpy.Preset.ScanpyV2Preview")). If it is not present, it’s computed with default parameters or `n_pcs` if present.

**use_rep** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead.

`'X'` or a key of [`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), i.e. `use_rep='k'` is `use=A.obsm['k']` and `use_rep='X'` is `use=A.X`.

**knn** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, use a hard threshold to restrict the number of neighbors to `n_neighbors`, that is, consider a knn graph. Otherwise, use a Gaussian Kernel to assign low weights to neighbors more distant than the `n_neighbors` nearest neighbor.

**method** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'umap'`, `'gauss'`, `'jaccard'`\] (default: `'umap'`)  
Kernel that derives connectivities from the kNN search output. The choice is independent of the kNN search backend, which is controlled by `transformer`. Use ‘umap’ \[[McInnes *et al.*, 2018](https://scanpy.scverse.org/en/stable/references.html#id45 "Leland McInnes, John Healy, and James Melville. Umap: uniform manifold approximation and projection for dimension reduction. 2018. URL: https://arxiv.org/abs/1802.03426, doi:10.48550/ARXIV.1802.03426.")\], ‘gauss’ (Gauss kernel following Coifman *et al.* \[[2005](https://scanpy.scverse.org/en/stable/references.html#id16 "R. R. Coifman, S. Lafon, A. B. Lee, M. Maggioni, B. Nadler, F. Warner, and S. W. Zucker. Geometric diffusions as a tool for harmonic analysis and structure definition of data: diffusion maps. Proceedings of the National Academy of Sciences, 102(21):7426–7431, may 2005. URL: https://doi.org/10.1073/pnas.0500334102, doi:10.1073/pnas.0500334102.")\] with adaptive width Haghverdi *et al.* \[[2016](https://scanpy.scverse.org/en/stable/references.html#id24 "Laleh Haghverdi, Maren Büttner, F Alexander Wolf, Florian Buettner, and Fabian J Theis. Diffusion pseudotime robustly reconstructs lineage branching. Nature Methods, 13(10):845–848, aug 2016. URL: https://doi.org/10.1038/nmeth.3971, doi:10.1038/nmeth.3971.")\]), or ‘jaccard’ (Jaccard kernel as in PhenoGraph, Levine *et al.* \[[2015](https://scanpy.scverse.org/en/stable/references.html#id40 "Jacob H. Levine, Erin F. Simonds, Sean C. Bendall, Kara L. Davis, El-ad D. Amir, Michelle D. Tadmor, Oren Litvin, Harris G. Fienberg, Astraea Jager, Eli R. Zunder, Rachel Finck, Amanda L. Gedman, Ina Radtke, James R. Downing, Dana Pe’er, and Garry P. Nolan. Data-driven phenotypic dissection of aml reveals progenitor-like cells that correlate with prognosis. Cell, 162(1):184–197, jul 2015. URL: https://doi.org/10.1016/j.cell.2015.05.047, doi:10.1016/j.cell.2015.05.047.")\]).

**transformer** `KnnTransformerLike` \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'pynndescent'`, `'sklearn'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
kNN search backend following the API of [`KNeighborsTransformer`](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsTransformer.html#sklearn.neighbors.KNeighborsTransformer "(in scikit-learn v1.9)"). See [Using other kNN libraries in Scanpy](https://scanpy.scverse.org/en/stable/how-to/knn-transformers.html) for more details. Also accepts the following known options:

`None` (the default)  
Behavior depends on data size. For small data, we will calculate exact kNN, otherwise we use [`PyNNDescentTransformer`](https://pynndescent.readthedocs.io/en/latest/api.html#pynndescent.pynndescent_.PyNNDescentTransformer "(in pynndescent)")

`'pynndescent'`  
[`PyNNDescentTransformer`](https://pynndescent.readthedocs.io/en/latest/api.html#pynndescent.pynndescent_.PyNNDescentTransformer "(in pynndescent)")

**metric** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'cityblock'`, `'cosine'`, `'euclidean'`, `'l1'`, `'l2'`, `'manhattan'`\] \| [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'braycurtis'`, `'canberra'`, `'chebyshev'`, `'correlation'`, `'dice'`, `'hamming'`, `'jaccard'`, `'kulsinski'`, `'mahalanobis'`, `'minkowski'`, `'rogerstanimoto'`, `'russellrao'`, `'seuclidean'`, `'sokalmichener'`, `'sokalsneath'`, `'sqeuclidean'`, `'yule'`\] \| [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")\], [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A known metric’s name or a callable that returns a distance. If `distances` is given, this parameter is simply stored in `.uns` (see below), otherwise defaults to `'euclidean'`.

*ignored if* `transformer` *is an instance.*

**metric_kwds** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Options for the metric.

*ignored if* `transformer` *is an instance.*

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

**key_added** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `out` instead.

`key_added='k'` wrote `.obsp['k_connectivities']`, `.obsp['k_distances']`, and `.uns['k']`. `out=A.obsp['k']` writes `.obsp['k']`, `.obsp['k_distances']`, and `.uns['k']` instead.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Return a copy instead of writing to adata.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`NeighborsResult`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.NeighborsResult.html#scanpy.pp.NeighborsResult "scanpy.neighbors._types.NeighborsResult") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the outputs if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`adata.obsp['connectivities']`[`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") (dtype `float`)  
Weighted adjacency matrix of the neighborhood graph of data points. Weights should be interpreted as connectivities.

`adata.obsp['distances']`[`scipy.sparse.csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") (dtype `float`)  
Distance matrix of the nearest neighbors search. Each row (cell) has `n_neighbors`-1 non-zero entries. These are the distances to their `n_neighbors`-1 nearest neighbors (excluding the cell itself).

`adata.uns['neighbors']`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")  
neighbors parameters, and the `.obsp` keys the matrices were written to.

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> # Basic usage
    >>> sc.pp.neighbors(adata, 20, metric="cosine")
    >>> # Provide your own transformer for more control and flexibility
    >>> from sklearn.neighbors import KNeighborsTransformer
    >>> transformer = KNeighborsTransformer(
    ...     n_neighbors=10, metric="manhattan", algorithm="kd_tree"
    ... )
    >>> sc.pp.neighbors(adata, transformer=transformer)
    >>> # now you can e.g. access the index: `transformer._tree`

See also

[Using other kNN libraries in Scanpy](https://scanpy.scverse.org/en/stable/how-to/knn-transformers.html)
