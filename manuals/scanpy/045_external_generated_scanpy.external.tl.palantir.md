# scanpy.external.tl.palantir

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.palantir.html

scanpy.external.tl.palantir(*adata*, *\**, *n_components=10*, *knn=30*, *alpha=0*, *use_adjacency_matrix=False*, *distances_key=None*, *n_eigs=None*, *impute_data=True*, *n_steps=3*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_palantir.py#L17-L258)  
Run Diffusion maps using the adaptive anisotropic kernel \[[Setty *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id62 "Manu Setty, Vaidotas Kiseliovas, Jacob Levine, Adam Gayoso, Linas Mazutis, and Dana Pe’er. Characterization of cell fate probabilities in single-cell data with palantir. Nature Biotechnology, 37(4):451–460, mar 2019. URL: https://doi.org/10.1038/s41587-019-0068-4, doi:10.1038/s41587-019-0068-4.")\].

Deprecated: The function palantir is deprecated and will be removed in the future. Use :func:\`palantir.utils.run_diffusion_maps\` and :func:\`palantir.utils.determine_multiscale_space\` directly.

Deprecated since version 1.13.0: Use [`palantir.utils.run_diffusion_maps()`](https://palantir.readthedocs.io/en/stable/utils.html#palantir.utils.run_diffusion_maps "(in Palantir)") and [`palantir.utils.determine_multiscale_space()`](https://palantir.readthedocs.io/en/stable/utils.html#palantir.utils.determine_multiscale_space "(in Palantir)") directly.

Palantir is an algorithm to align cells along differentiation trajectories. Palantir models differentiation as a stochastic process where stem cells differentiate to terminally differentiated cells by a series of steps through a low dimensional phenotypic manifold. Palantir effectively captures the continuity in cell states and the stochasticity in cell fate determination. Palantir has been designed to work with multidimensional single cell data from diverse technologies such as Mass cytometry and single cell RNA-seq.

Note

More information and bug reports [here](https://github.com/dpeerlab/Palantir).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
An AnnData object.

**n_components** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)  
Number of diffusion components.

**knn** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `30`)  
Number of nearest neighbors for graph construction.

**alpha** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0`)  
Normalization parameter for the diffusion operator.

**use_adjacency_matrix** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Use adaptive anisotropic adjacency matrix, instead of PCA projections (default) to compute diffusion components.

**distances_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
With `use_adjacency_matrix=True`, use the indicated distances key for `.obsp`. If `None`, `'distances'`.

**n_eigs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of eigen vectors to use. If `None` specified, the number of eigen vectors will be determined using eigen gap. Passed to `palantir.utils.determine_multiscale_space`.

**impute_data** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Impute data using MAGIC.

**n_steps** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `3`)  
Number of steps in the diffusion operator. Passed to `palantir.utils.run_magic_imputation`.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Return a copy instead of writing to `adata`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Depending on `copy`, returns or updates `adata` with the following fields:

**Diffusion maps**,  
used for magic imputation, and to generate multi-scale data matrix,

- X_palantir_diff_comp - [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") ([`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), dtype `float`)  
  Array of Diffusion components.

- palantir_EigenValues - [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") ([`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)"), dtype `float`)  
  Array of corresponding eigen values.

- palantir_diff_op - [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") ([`obsp`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsp.html#anndata.AnnData.obsp "(in anndata v0.13.3.post0)"), dtype `float`)  
  The diffusion operator matrix.

**Multi scale space results**,  
used to build tsne on diffusion components, and to compute branch probabilities and waypoints,

- X_palantir_multiscale - [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") ([`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), dtype `float`)  
  Multi scale data matrix.

**MAGIC imputation**,  
used for plotting gene expression on tsne, and gene expression trends,

- palantir_imp - [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") ([`layers`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html#anndata.AnnData.layers "(in anndata v0.13.3.post0)"), dtype `float`)  
  Imputed data matrix (MAGIC imputation).

Example

    >>> import scanpy.external as sce
    >>> import scanpy as sc

A sample data is available [here](https://github.com/dpeerlab/Palantir/tree/master/data).

**Load sample data**

    >>> adata = sc.io.read_csv(
    ...     filename="Palantir/data/marrow_sample_scseq_counts.csv.gz"
    ... )

*Cleanup and normalize*

    >>> sc.pp.filter_cells(adata, min_counts=1000)
    >>> sc.pp.filter_genes(adata, min_counts=10)
    >>> sc.pp.normalize_total(adata)
    >>> sc.pp.log1p(adata)

**Data preprocessing**

Palantir builds diffusion maps using one of two optional inputs:

*Principal component analysis*

    >>> sc.pp.pca(adata, n_comps=300)

or,

*Nearist neighbors graph*

    >>> sc.pp.neighbors(adata, knn=30)

*Diffusion maps*

Palantir determines the diffusion maps of the data as an estimate of the low dimensional phenotypic manifold of the data.

    >>> sce.tl.palantir(adata, n_components=5, knn=30)
    FutureWarning: The function palantir is deprecated and will be removed in the future. Use :func:`palantir.utils.run_diffusion_maps` and :func:`palantir.utils.determine_multiscale_space` directly.
        sce.tl.palantir(adata, n_components=5, knn=30)

if pre-computed distances are to be used,

    >>> sce.tl.palantir(
    ...     adata,
    ...     n_components=5,
    ...     knn=30,
    ...     use_adjacency_matrix=True,
    ...     distances_key="distances",
    ... )
    FutureWarning: The function palantir is deprecated and will be removed in the future. Use :func:`palantir.utils.run_diffusion_maps` and :func:`palantir.utils.determine_multiscale_space` directly.
        sce.tl.palantir(

**Visualizing Palantir results**

*tSNE visualization*

important for Palantir!

Palantir constructs the tSNE map in the embedded space since these maps better represent the differentiation trajectories.

    >>> sc.tl.tsne(adata, n_pcs=2, use_rep="X_palantir_multiscale", perplexity=150)

*tsne by cell size*

    >>> sc.pl.tsne(adata, color="n_counts")

*Imputed gene expression visualized on tSNE maps*

    >>> sc.pl.tsne(
    ...     adata,
    ...     gene_symbols=["CD34", "MPO", "GATA1", "IRF8"],
    ...     layer="palantir_imp",
    ...     color=["CD34", "MPO", "GATA1", "IRF8"],
    ... )

**Running Palantir**

Palantir can be run by specifying an approximate early cell. While Palantir automatically determines the terminal states, they can also be specified using the `termine_states` parameter.

    >>> start_cell = "Run5_164698952452459"
    >>> pr_res = sce.tl.palantir_results(
    ...     adata,
    ...     early_cell=start_cell,
    ...     ms_data="X_palantir_multiscale",
    ...     num_waypoints=500,
    ... )
    FutureWarning: The function palantir_results is deprecated and will be removed in the future. Use :func:`palantir.core.run_palantir` directly.
        pr_res = sce.tl.palantir_results(

Note

A `start_cell` must be defined for every data set. The start cell for this dataset was chosen based on high expression of CD34.

At this point the returned Palantir object `pr_res` can be used for all downstream analysis and plotting. Please consult this notebook [Palantir_sample_notebook.ipynb](https://github.com/dpeerlab/Palantir/blob/master/notebooks/Palantir_sample_notebook.ipynb). It provides a comprehensive guide to draw *gene expression trends*, amongst other things.
