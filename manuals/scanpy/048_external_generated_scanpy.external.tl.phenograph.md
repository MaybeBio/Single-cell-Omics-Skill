# scanpy.external.tl.phenograph

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.phenograph.html

scanpy.external.tl.phenograph(*data*, *clustering_algo='louvain'*, *\**, *k=30*, *directed=False*, *prune=False*, *min_cluster_size=10*, *jaccard=True*, *primary_metric='euclidean'*, *n_jobs=-1*, *q_tol=0.001*, *louvain_time_limit=2000*, *nn_method='kdtree'*, *partition_type=None*, *resolution_parameter=1*, *n_iterations=-1*, *use_weights=True*, *seed=None*, *copy=False*, *\*\*kargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_phenograph.py#L25-L285)  
PhenoGraph clustering \[[Levine *et al.*, 2015](https://scanpy.scverse.org/en/stable/references.html#id40 "Jacob H. Levine, Erin F. Simonds, Sean C. Bendall, Kara L. Davis, El-ad D. Amir, Michelle D. Tadmor, Oren Litvin, Harris G. Fienberg, Astraea Jager, Eli R. Zunder, Rachel Finck, Amanda L. Gedman, Ina Radtke, James R. Downing, Dana Pe’er, and Garry P. Nolan. Data-driven phenotypic dissection of aml reveals progenitor-like cells that correlate with prognosis. Cell, 162(1):184–197, jul 2015. URL: https://doi.org/10.1016/j.cell.2015.05.047, doi:10.1016/j.cell.2015.05.047.")\].

Deprecated: The function phenograph is deprecated and will be removed in the future. Use :func:\`scanpy.pp.neighbors\` with \`\`method=’jaccard’\`\`, followed by :func:\`scanpy.tl.leiden\` for clustering and \`cellmapper \<https://github.com/quadbio/cellmapper\>\`\_ for label transfer.

Deprecated since version 1.13.0: Use [`scanpy.pp.neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") with `method='jaccard'`, followed by [`scanpy.tl.leiden()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.leiden.html#scanpy.tl.leiden "scanpy.tl.leiden") for clustering and [cellmapper](https://github.com/quadbio/cellmapper) for label transfer.

**PhenoGraph** is a clustering method designed for high-dimensional single-cell data. It works by creating a graph (“network”) representing phenotypic similarities between cells and then identifying communities in this graph. It supports both [Louvain](https://louvain-igraph.readthedocs.io/en/latest/index.html "(in louvain v0.8)") and [Leiden](https://leidenalg.readthedocs.io/en/latest/reference.html "(in leidenalg v0.10)") algorithms for community detection.

Note

More information and bug reports [here](https://github.com/dpeerlab/PhenoGraph).

Parameters:  
**data** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`spmatrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.spmatrix.html#scipy.sparse.spmatrix "(in SciPy v1.18.0)") \| [`sparray`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray "(in SciPy v1.18.0)")  
AnnData, or Array of data to cluster, or sparse matrix of k-nearest neighbor graph. If ndarray, n-by-d array of n cells in d dimensions. if sparse matrix, n-by-n adjacency matrix.

**clustering_algo** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'louvain'`, `'leiden'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `'louvain'`)  
Choose between `'Louvain'` or `'Leiden'` algorithm for clustering.

**k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
Number of nearest neighbors to use in first step of graph construction.

**directed** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Whether to use a symmetric (default) or asymmetric (`'directed'`) graph. The graph construction process produces a directed graph, which is symmetrized by one of two methods (see `prune` below).

**prune** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
`prune=False`, symmetrize by taking the average between the graph and its transpose. `prune=True`, symmetrize by taking the product between the graph and its transpose.

**min_cluster_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)  
Cells that end up in a cluster smaller than min_cluster_size are considered outliers and are assigned to -1 in the cluster labels.

**jaccard** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
If `True`, use Jaccard metric between k-neighborhoods to build graph. If `False`, use a Gaussian kernel.

**primary_metric** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'euclidean'`, `'manhattan'`, `'correlation'`, `'cosine'`\] (default: `'euclidean'`)  
Distance metric to define nearest neighbors. Note that performance will be slower for correlation and cosine.

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `-1`)  
Nearest Neighbors and Jaccard coefficients will be computed in parallel using n_jobs. If 1 is given, no parallelism is used. If set to -1, all CPUs are used. For n_jobs below -1, `n_cpus + 1 + n_jobs` are used.

**q_tol** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.001`)  
Tolerance, i.e. precision, for monitoring modularity optimization.

**louvain_time_limit** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2000`)  
Maximum number of seconds to run modularity optimization. If exceeded the best result so far is returned.

**nn_method** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'kdtree'`, `'brute'`\] (default: `'kdtree'`)  
Whether to use brute force or kdtree for nearest neighbor search. For very large high-dimensional data sets, brute force, with parallel computation, performs faster than kdtree.

**partition_type** [`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`MutableVertexPartition`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.VertexPartition.MutableVertexPartition "(in leidenalg v0.10)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Defaults to [`RBConfigurationVertexPartition`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.RBConfigurationVertexPartition "(in leidenalg v0.10)"). For the available options, consult the documentation for [`find_partition()`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.find_partition "(in leidenalg v0.10)").

**resolution_parameter** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1`)  
A parameter value controlling the coarseness of the clustering in Leiden. Higher values lead to more clusters. Set to `None` if overriding `partition_type` to one that does not accept a `resolution_parameter`.

**n_iterations** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `-1`)  
Number of iterations to run the Leiden algorithm. If the number of iterations is negative, the Leiden algorithm is run until an iteration in which there was no improvement.

**use_weights** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Use vertices in the Leiden computation.

**seed** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Leiden initialization of the optimization.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Return a copy or write to `adata`.

**kargs** [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")  
Additional arguments passed to [`find_partition()`](https://leidenalg.readthedocs.io/en/latest/reference.html#leidenalg.find_partition "(in leidenalg v0.10)") and the constructor of the `partition_type`.

Return type:  
[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), [`spmatrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.spmatrix.html#scipy.sparse.spmatrix "(in SciPy v1.18.0)") \| [`sparray`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.sparray.html#scipy.sparse.sparray "(in SciPy v1.18.0)"), [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Depending on `copy`, returns or updates `adata` with the following fields:

**communities** - [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") ([`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)"), dtype `int`)  
integer array of community assignments for each row in data.

**graph** - [`spmatrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.spmatrix.html#scipy.sparse.spmatrix "(in SciPy v1.18.0)") ([`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsp.html#anndata.AnnData.obsp "(in anndata v0.13.3.post0)"), dtype `float`)  
the graph that was used for clustering.

**Q** - `float` ([`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)"), dtype `float`)  
the modularity score for communities on graph.

Example

    >>> from anndata import AnnData
    >>> import scanpy as sc
    >>> import scanpy.external as sce
    >>> import numpy as np
    >>> import pandas as pd

With annotated data as input:

    >>> adata = sc.datasets.pbmc3k()
    >>> sc.pp.normalize_total(adata)

Then do PCA:

    >>> sc.pp.pca(adata, n_comps=100)

Compute phenograph clusters:

**Louvain** community detection

    >>> sce.tl.phenograph(adata, clustering_algo="louvain", k=30)
    FutureWarning: The function phenograph is deprecated and will be removed in the future. Use :func:`scanpy.pp.neighbors` with ``method='jaccard'``, followed by :func:`scanpy.tl.leiden` for clustering and `cellmapper <https://github.com/quadbio/cellmapper>`_ for label transfer.
        sce.tl.phenograph(adata, clustering_algo="louvain", k=30)

**Leiden** community detection

    >>> sce.tl.phenograph(adata, clustering_algo="leiden", k=30)
    FutureWarning: The function phenograph is deprecated and will be removed in the future. Use :func:`scanpy.pp.neighbors` with ``method='jaccard'``, followed by :func:`scanpy.tl.leiden` for clustering and `cellmapper <https://github.com/quadbio/cellmapper>`_ for label transfer.
        sce.tl.phenograph(adata, clustering_algo="leiden", k=30)

Return only `Graph` object

    >>> sce.tl.phenograph(adata, clustering_algo=None, k=30)
    FutureWarning: The function phenograph is deprecated and will be removed in the future. Use :func:`scanpy.pp.neighbors` with ``method='jaccard'``, followed by :func:`scanpy.tl.leiden` for clustering and `cellmapper <https://github.com/quadbio/cellmapper>`_ for label transfer.
        sce.tl.phenograph(adata, clustering_algo=None, k=30)

Now to show phenograph on tSNE (for example):

Compute tSNE:

    >>> sc.tl.tsne(adata, random_state=7)

Plot phenograph clusters on tSNE:

    >>> sc.pl.tsne(
    ...     adata,
    ...     color=["pheno_louvain", "pheno_leiden"],
    ...     s=100,
    ...     palette=sc.pl.palettes.vega_20_scanpy,
    ...     legend_fontsize=10,
    ... )

Cluster and cluster centroids for input Numpy ndarray

    >>> data = np.random.default_rng().random((1000, 40))
    >>> df = pd.DataFrame(data)
    >>> df.index, df.columns = (
    ...     map(str, df.index),
    ...     map(str, df.columns),
    ... )
    >>> adata = AnnData(df)
    >>> sc.pp.pca(adata, n_comps=20)
    >>> sce.tl.phenograph(adata, clustering_algo="leiden", k=50)
    FutureWarning: The function phenograph is deprecated and will be removed in the future. Use :func:`scanpy.pp.neighbors` with ``method='jaccard'``, followed by :func:`scanpy.tl.leiden` for clustering and `cellmapper <https://github.com/quadbio/cellmapper>`_ for label transfer.
        sce.tl.phenograph(adata, clustering_algo="leiden", k=50)
    >>> sc.tl.tsne(adata, random_state=1)
    >>> sc.pl.tsne(
    ...     adata,
    ...     color=["pheno_leiden"],
    ...     s=100,
    ...     palette=sc.pl.palettes.vega_20_scanpy,
    ...     legend_fontsize=10,
    ... )
