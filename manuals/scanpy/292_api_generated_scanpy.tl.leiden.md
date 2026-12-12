# scanpy.tl.leiden

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.leiden.html

scanpy.tl.leiden(*adata*, *resolution=1*, *\**, *restrict_to=None*, *rng=None*, *directed=None (in 2.0: True for 'igraph' and 'leidenalg')*, *use_weights=True*, *n_iterations=-1*, *partition_type=None*, *flavor='leidenalg' (sc.settings.preset='scanpy-v1' – changes in 2.0)*, *n_jobs=None*, *use=None*, *out=False*, *adjacency=None*, *neighbors_key=None*, *obsp=None*, *key_added=None*, *copy=False*, *\*\*clustering_args*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_leiden.py#L60-L292)  
Cluster cells into subgroups \[[Traag *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id70 "V. A. Traag, L. Waltman, and N. J. van Eck. From louvain to leiden: guaranteeing well-connected communities. Scientific Reports, mar 2019. URL: https://doi.org/10.1038/s41598-019-41695-z, doi:10.1038/s41598-019-41695-z.")\].

Cluster cells using the Leiden algorithm \[[Traag *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id70 "V. A. Traag, L. Waltman, and N. J. van Eck. From louvain to leiden: guaranteeing well-connected communities. Scientific Reports, mar 2019. URL: https://doi.org/10.1038/s41598-019-41695-z, doi:10.1038/s41598-019-41695-z.")\], an improved version of the Louvain algorithm \[[Blondel *et al.*, 2008](https://scanpy.scverse.org/en/stable/references.html#id10 "Vincent D Blondel, Jean-Loup Guillaume, Renaud Lambiotte, and Etienne Lefebvre. Fast unfolding of communities in large networks. Journal of Statistical Mechanics: Theory and Experiment, 2008(10):P10008, oct 2008. URL: https://doi.org/10.1088/1742-5468/2008/10/P10008, doi:10.1088/1742-5468/2008/10/p10008.")\]. It was proposed for single-cell analysis by Levine *et al.* \[[2015](https://scanpy.scverse.org/en/stable/references.html#id40 "Jacob H. Levine, Erin F. Simonds, Sean C. Bendall, Kara L. Davis, El-ad D. Amir, Michelle D. Tadmor, Oren Litvin, Harris G. Fienberg, Astraea Jager, Eli R. Zunder, Rachel Finck, Amanda L. Gedman, Ina Radtke, James R. Downing, Dana Pe’er, and Garry P. Nolan. Data-driven phenotypic dissection of aml reveals progenitor-like cells that correlate with prognosis. Cell, 162(1):184–197, jul 2015. URL: https://doi.org/10.1016/j.cell.2015.05.047, doi:10.1016/j.cell.2015.05.047.")\].

This requires having run [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") or [`bbknn()`](https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.pp.bbknn.html#scanpy.external.pp.bbknn "scanpy.external.pp.bbknn") first.

| Array type                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | supported | … experimentally in dask [`Array`](https://docs.dask.org/en/stable/generated/dask.array.Array.html#dask.array.Array "(in Dask)") |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------------------------------------------------------------|
| [`numpy.ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | ✅        | ❌                                                                                                                               |
| `scipy.sparse.{`[`csr`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)")`,`[`csc`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)")`}_{`[`array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)")`,`[`matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)")`}` | ✅        | ❌                                                                                                                               |
| [Array API](https://data-apis.org/array-api/latest/)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | ❌        | ❌                                                                                                                               |

[Array type support](https://scanpy.scverse.org/en/stable/api/index.html#array-support)

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**resolution** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1`)  
A parameter value controlling the coarseness of the clustering. Higher values lead to more clusters. Set to `None` if overriding `partition_type` to one that doesn’t accept a `resolution_parameter`.

**rng** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`integer`](https://numpy.org/doc/stable/reference/arrays.scalars.html#numpy.integer "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`SeedSequence`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.SeedSequence.html#numpy.random.SeedSequence "(in NumPy v2.5)") \| [`Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)") \| [`BitGenerator`](https://numpy.org/doc/stable/reference/random/bit_generators/generated/numpy.random.BitGenerator.html#numpy.random.BitGenerator "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random number generation to control stochasticity.

If a type:`SeedLike` value, it’s used to seed a new random number generator; If a [`numpy.random.Generator`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.Generator "(in NumPy v2.5)"), `rng`’s state will be directly advanced; If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), a non-reproducible random number generator is used. See [`numpy.random.default_rng()`](https://numpy.org/doc/stable/reference/random/generator.html#numpy.random.default_rng "(in NumPy v2.5)") for more details.

The default value matches legacy scanpy behavior and will change to `None` in scanpy 2.0.

**restrict_to** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Restrict the clustering to the categories within the key for sample annotation, tuple needs to contain `(obs_key, list_of_categories)`.

**directed** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| `Default` \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None (in 2.0: True for 'igraph' and 'leidenalg')`)  
Whether to treat the graph as directed or undirected. `None` means directed for `flavor='leidenalg'` and undirected otherwise. `flavor='networkit'` only supports undirected graphs.

**use_weights** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, edge weights from the graph are used in the computation (placing more emphasis on stronger edges).

**n_iterations** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `-1`)  
How many iterations of the Leiden clustering algorithm to perform. Positive values above 2 define the total number of iterations to perform, -1 has the algorithm run until it reaches its optimal clustering. 2 is faster and the default for underlying packages.

**partition_type** [`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`MutableVertexPartition`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.VertexPartition.MutableVertexPartition "(in leidenalg v0.10)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Type of partition to use. Defaults to [`RBConfigurationVertexPartition`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.RBConfigurationVertexPartition "(in leidenalg v0.10)"). For the available options, consult the documentation for [`find_partition()`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.find_partition "(in leidenalg v0.10)").

**flavor** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'leidenalg'`, `'igraph'`, `'networkit'`\] \| `Default` (default: `'leidenalg' (sc.settings.preset='scanpy-v1' – changes in 2.0)`)  
Which package’s implementation to use. `'networkit'` runs in parallel (see `n_jobs`).

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of threads for `flavor='networkit'` (`-1` means all cores). With multiple threads, results for the same `rng` are similar but not identical, so `None` means [`scanpy.settings.n_jobs`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.n_jobs "scanpy.settings.n_jobs") if `rng=None` is passed and `1` otherwise, for exact reproducibility.

**use** [`GraphAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.GraphAcc.html#anndata.acc.GraphAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The neighborhood graph (connectivities) to use, e.g. `A.obsp['k']` after `sc.pp.neighbors(adata, out=A.obsp['k'])`, or any other graph. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d, e.g. `'obsp.k'`. If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), the one [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") wrote by default.

**out** [`AdRef`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdRef.html#anndata.acc.AdRef "(in anndata v0.13.3.post0)")\[[`Idx2D`](https://anndata.scverse.org/en/stable/generated/anndata.acc.Idx2D.html#anndata.acc.Idx2D "(in anndata v0.13.3.post0)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Where to write the cluster labels. Given by an accessor, e.g. `A.obs['clusters']`. [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`anndata.acc.AdAcc.resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. Accompanying [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") entries are stored under the same key. If [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)"), the cluster labels is returned instead of written. If [`False`](https://docs.python.org/3/builtins/constants.html#False "(in Python v3.15)"), it is written to `.obs['leiden']` and `.uns['leiden']` (`'leiden_R'` if `restrict_to` is passed).

**key_added** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `out` instead.

`key_added='k'` is `out=A.obs['k']`.

**adjacency** [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Store the graph in `.obsp` and pass `use=A.obsp[...]` instead.

Sparse adjacency matrix of the graph, defaults to neighbors connectivities.

**neighbors_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use` instead, e.g. `use=A.obsp['k_connectivities']` for `neighbors_key='k'`.

Use neighbors connectivities as adjacency. If not specified, leiden looks at .obsp\[‘connectivities’\] for connectivities (default storage place for pp.neighbors). If specified, leiden looks at .obsp\[.uns\[neighbors_key\]\[‘connectivities_key’\]\] for connectivities.

**obsp** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Use `use=A.obsp[...]` instead.

Use .obsp\[obsp\] as adjacency. You can’t specify both `obsp` and `neighbors_key` at the same time.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Deprecated since version 1.13.0: Copy `adata` before calling this function instead.

Whether to copy `adata` or modify it inplace.

**\*\*clustering_args**  
Any further arguments to pass to [`find_partition()`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.find_partition "(in leidenalg v0.10)") (which in turn passes arguments to the `partition_type`) or [`igraph.Graph.community_leiden()`](https://python.igraph.org/en/stable/api/igraph.Graph.html#community_leiden "(in igraph stable)") from `igraph`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`Categorical`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Categorical.html#pandas.Categorical "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Returns the cluster labels if `out=True`, else `None`. By default sets the following fields (see `out` for others):

`adata.obs['leiden']`[`pandas.Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") (dtype `category`)  
Array of dim (number of samples) that stores the subgroup id (`'0'`, `'1'`, …) for each cell.

`adata.uns['leiden']['params']`[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")  
A dict with the values for the parameters `resolution`, `n_iterations`, and `random_state` (if applicable).

`adata.uns['leiden']['modularity']`[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")  
The modularity score of the final clustering, as calculated by the `flavor`. Use [`scanpy.metrics.modularity()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.metrics.modularity.html#scanpy.metrics.modularity "scanpy.metrics.modularity")`(adata, mode='calculate' | 'update')` to calculate a score independent of `flavor`.
