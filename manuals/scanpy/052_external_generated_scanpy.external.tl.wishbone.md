# scanpy.external.tl.wishbone

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.wishbone.html

scanpy.external.tl.wishbone(*adata*, *start_cell*, *\**, *branch=True*, *k=15*, *components=(1, 2, 3)*, *num_waypoints=250*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_wishbone.py#L19-L164)  
Identify bifurcating developmental trajectories from single-cell data \[[Setty *et al.*, 2016](https://scanpy.scverse.org/en/stable/references.html#id61 "Manu Setty, Michelle D Tadmor, Shlomit Reich-Zeliger, Omer Angel, Tomer Meir Salame, Pooja Kathail, Kristy Choi, Sean Bendall, Nir Friedman, and Dana Pe’er. Wishbone identifies bifurcating developmental trajectories from single-cell data. Nature Biotechnology, 34(6):637–645, may 2016. URL: https://doi.org/10.1038/nbt.3569, doi:10.1038/nbt.3569.")\].

Deprecated: The function wishbone is deprecated and will be removed in the future. Use :func:\`palantir.core.run_palantir\` from Wishbone’s successor \`palantir \<https://github.com/dpeerlab/Palantir\>\`\_ instead.

Deprecated since version 1.13.0: Use [`palantir.core.run_palantir()`](https://palantir.readthedocs.io/en/stable/core.html#palantir.core.run_palantir "(in Palantir)") from Wishbone’s successor [palantir](https://github.com/dpeerlab/Palantir) instead.

Wishbone is an algorithm for positioning single cells along bifurcating developmental trajectories with high resolution. Wishbone uses multi-dimensional single-cell data, such as mass cytometry or RNA-Seq data, as input and orders cells according to their developmental progression, and it pinpoints bifurcation points by labeling each cell as pre-bifurcation or as one of two post-bifurcation cell fates.

Note

More information and bug reports [here](https://github.com/dpeerlab/wishbone).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**start_cell** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Desired start cell from `obs_names`.

**branch** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Use True for Wishbone and False for Wanderlust.

**k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `15`)  
Number of nearest neighbors for graph construction.

**components** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] (default: `(1, 2, 3)`)  
Components to use for running Wishbone.

**num_waypoints** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`Collection`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Collection "(in Python v3.15)") (default: `250`)  
Number of waypoints to sample.

Returns:  
Updates `adata` with the following fields:

`trajectory_wishbone`(`adata.obs`, dtype `float64`)  
Computed trajectory positions.

`branch_wishbone`(`adata.obs`, dtype `int64`)  
Assigned branches.

Example

    >>> import scanpy.external as sce
    >>> import scanpy as sc

**Loading Data and Pre-processing**

    >>> adata = sc.datasets.pbmc3k()
    >>> sc.pp.normalize_total(adata)
    >>> sc.pp.pca(adata)
    >>> sc.tl.tsne(adata=adata, n_pcs=5, perplexity=30)
    >>> sc.pp.neighbors(adata, n_pcs=15, n_neighbors=10)
    >>> sc.tl.diffmap(adata, n_comps=10)

**Running Wishbone Core Function**

Usually, the start cell for a dataset should be chosen based on high expression of the gene of interest:

    >>> sce.tl.wishbone(
    ...     adata=adata, start_cell='ACAAGAGACTTATC-1',
    ...     components=[2, 3], num_waypoints=150,
    ... )
    FutureWarning: The function wishbone is deprecated and will be removed in the future. Use :func:`palantir.core.run_palantir` from Wishbone’s successor `palantir <https://github.com/dpeerlab/Palantir>`_ instead.
        sce.tl.wishbone(

**Visualizing Wishbone results**

    >>> sc.pl.tsne(adata, color=['trajectory_wishbone', 'branch_wishbone'])
    >>> markers = ['C1QA', 'PSAP', 'CD79A', 'CD79B', 'CST3', 'LYZ', 'MALAT1']
    >>> sce.pl.wishbone_marker_trajectory(adata, markers, show=True)
    FutureWarning: The function wishbone_marker_trajectory is deprecated and will be removed in the future. Use :func:`palantir.plot.plot_gene_trends` from Wishbone’s successor `palantir <https://github.com/dpeerlab/Palantir>`_ instead.
        sce.pl.wishbone_marker_trajectory(adata, markers, show=True)

For further demonstration of Wishbone methods and visualization please follow the notebooks in the package [Wishbone_for_single_cell_RNAseq.ipynb](https://github.com/dpeerlab/wishbone/tree/master/notebooks).
