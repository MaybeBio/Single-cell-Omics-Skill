# scanpy.tl.louvain

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.louvain.html

scanpy.tl.louvain(*adata*, *resolution=None*, *\**, *random_state=0*, *restrict_to=None*, *flavor='vtraag'*, *directed=True*, *use_weights=False*, *partition_type=None*, *partition_kwargs=mappingproxy({})*, *use=None*, *out=False*, *adjacency=None*, *neighbors_key=None*, *obsp=None*, *key_added=None*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_louvain.py#L55-L250)  
Cluster cells into subgroups \[[Blondel *et al.*, 2008](https://scanpy.scverse.org/en/stable/references.html#id10 "Vincent D Blondel, Jean-Loup Guillaume, Renaud Lambiotte, and Etienne Lefebvre. Fast unfolding of communities in large networks. Journal of Statistical Mechanics: Theory and Experiment, 2008(10):P10008, oct 2008. URL: https://doi.org/10.1088/1742-5468/2008/10/P10008, doi:10.1088/1742-5468/2008/10/p10008."), [Levine *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id40 "Jacob H. Levine, Erin F. Simonds, Sean C. Bendall, Kara L. Davis, El-ad D. Amir, Michelle D. Tadmor, Oren Litvin, Harris G. Fienberg, Astraea Jager, Eli R. Zunder, Rachel Finck, Amanda L. Gedman, Ina Radtke, James R. Downing, Dana Pe’er, and Garry P. Nolan. Data-driven phenotypic dissection of aml reveals progenitor-like cells that correlate with prognosis. Cell, 162(1):184–197, jul 2015. URL: https://doi.org/10.1016/j.cell.2015.05.047, doi:10.1016/j.cell.2015.05.047."), [Traag, 2015](https://scanpy.scverse.org/en/stable/references.html#id69 "Vincent Traag. Louvain-igraph: v0.5.3. 2015. URL: https://zenodo.org/record/35117, doi:10.5281/ZENODO.35117.")\].

Deprecated: The function louvain is deprecated and will be removed in the future. Use :func:\`scanpy.tl.leiden\` instead.

Deprecated since version 1.12.0: Use [`scanpy.tl.leiden()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.leiden.html#scanpy.tl.leiden "scanpy.tl.leiden") instead.

Cluster cells using the Louvain algorithm \[[Blondel *et al.*, 2008](https://scanpy.scverse.org/en/stable/references.html#id10 "Vincent D Blondel, Jean-Loup Guillaume, Renaud Lambiotte, and Etienne Lefebvre. Fast unfolding of communities in large networks. Journal of Statistical Mechanics: Theory and Experiment, 2008(10):P10008, oct 2008. URL: https://doi.org/10.1088/1742-5468/2008/10/P10008, doi:10.1088/1742-5468/2008/10/p10008.")\] in the implementation of Traag \[[2015](https://scanpy.scverse.org/en/stable/references.html#id69 "Vincent Traag. Louvain-igraph: v0.5.3. 2015. URL: https://zenodo.org/record/35117, doi:10.5281/ZENODO.35117.")\]. The Louvain algorithm was proposed for single-cell analysis by Levine *et al.* \[[2015](https://scanpy.scverse.org/en/stable/references.html#id40 "Jacob H. Levine, Erin F. Simonds, Sean C. Bendall, Kara L. Davis, El-ad D. Amir, Michelle D. Tadmor, Oren Litvin, Harris G. Fienberg, Astraea Jager, Eli R. Zunder, Rachel Finck, Amanda L. Gedman, Ina Radtke, James R. Downing, Dana Pe’er, and Garry P. Nolan. Data-driven phenotypic dissection of aml reveals progenitor-like cells that correlate with prognosis. Cell, 162(1):184–197, jul 2015. URL: https://doi.org/10.1016/j.cell.2015.05.047, doi:10.1016/j.cell.2015.05.047.")\].

This requires having run [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") or [`bbknn()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.bbknn.html#scanpy.pp.bbknn "scanpy.pp.bbknn") first (see `use`).

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**resolution** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
For the default flavor (`'vtraag'`) or for `` `RAPIDS` ``, you can provide a resolution (higher resolution means finding more and smaller clusters), which defaults to 1.0. See “Time as a resolution parameter” in Lambiotte *et al.* \[[2014](https://scanpy.scverse.org/en/stable/references.html#id37 "Renaud Lambiotte, Jean-Charles Delvenne, and Mauricio Barahona. Random walks, markov processes and the multiscale modular organization of complex networks. IEEE Transactions on Network Science and Engineering, 1(2):76–90, jul 2014. URL: https://doi.org/10.1109/TNSE.2015.2391998, doi:10.1109/tnse.2015.2391998.")\].

**random_state** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`RandomState`](https://numpy.org/doc/stable/reference/random/legacy.html#numpy.random.RandomState "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `0`)  
Change the initialization of the optimization.

**restrict_to** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain `(obs_key, list_of_categories)`.

**flavor** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'vtraag'`, `'igraph'`\] (default: `'vtraag'`)  
Choose between to packages for computing the clustering.

`'vtraag'`  
Much more powerful than `'igraph'`, and the default.

`'igraph'`  
Built in `igraph` method.

**directed** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Interpret the graph as directed?

**use_weights** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Use weights from knn graph.

**partition_type** [`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`MutableVertexPartition`](https://louvain-igraph.readthedocs.io/en/latest/reference.html#louvain.VertexPartition.MutableVertexPartition "(in louvain v0.8)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Type of partition to use. Only a valid argument if `flavor` is `'vtraag'`.

**partition_kwargs** [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\] (default: `mappingproxy({})`)  
Key word arguments to pass to partitioning, if `vtraag` method is being used.

**use** [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The neighborhood graph (connectivities) to use, e.g. `A.obsp['k']` after `sc.pp.neighbors(adata, out=A.obsp['k'])`, or any other graph. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsp.k'`. If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), the one [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") wrote by default.

**out** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the cluster labels. Given by an accessor, e.g. `A.obs['clusters']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. Accompanying [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entries are stored under the same key. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the cluster labels is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to `.obs['louvain']` and `.uns['louvain']` (`'louvain_R'` if `restrict_to` is passed).

**key_added** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `out` instead.

`key_added='k'` is `out=A.obs['k']`.

**adjacency** [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Store the graph in `.obsp` and pass `use=A.obsp[...]` instead.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead, e.g. `use=A.obsp['k_connectivities']` for `neighbors_key='k'`.

Use neighbors connectivities as adjacency. If not specified, louvain looks at .obsp\[‘connectivities’\] for connectivities (default storage place for pp.neighbors). If specified, louvain looks at .obsp\[.uns\[neighbors_key\]\[‘connectivities_key’\]\] for connectivities.

**obsp** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use=A.obsp[...]` instead.

Use .obsp\[obsp\] as adjacency. You can’t specify both `obsp` and `neighbors_key` at the same time.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Copy adata or modify it inplace.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`Categorical`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Categorical.html#pandas.Categorical "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the cluster labels if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`adata.obs['louvain']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `category`)  
Array of dim (number of samples) that stores the subgroup id (`'0'`, `'1'`, …) for each cell.

`adata.uns['louvain']['params']`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")  
A dict with the values for the parameters `resolution`, `random_state`, and `n_iterations`.
