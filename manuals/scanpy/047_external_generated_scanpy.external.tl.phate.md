# scanpy.external.tl.phate

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.phate.html

scanpy.external.tl.phate(*adata*, *n_components=2*, *\**, *k=5*, *a=15*, *n_landmark=2000*, *t='auto'*, *gamma=1.0*, *n_pca=100*, *knn_dist='euclidean'*, *mds_dist='euclidean'*, *mds='metric'*, *n_jobs=None*, *random_state=None*, *verbose=None*, *copy=False*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_phate.py#L21-L176)  
PHATE \[[Moon *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id47 "Kevin R. Moon, David van Dijk, Zheng Wang, Scott Gigante, Daniel B. Burkhardt, William S. Chen, Kristina Yim, Antonia van den Elzen, Matthew J. Hirn, Ronald R. Coifman, Natalia B. Ivanova, Guy Wolf, and Smita Krishnaswamy. Visualizing structure and transitions in high-dimensional biological data. Nature Biotechnology, 37(12):1482–1492, dec 2019. URL: https://doi.org/10.1038/s41587-019-0336-3, doi:10.1038/s41587-019-0336-3.")\].

Deprecated: The function phate is deprecated and will be removed in the future. Use the \`phate \<https://github.com/KrishnaswamyLab/PHATE\>\`\_ package directly.

Deprecated since version 1.13.0: Use the [phate](https://github.com/KrishnaswamyLab/PHATE) package directly.

Potential of Heat-diffusion for Affinity-based Trajectory Embedding (PHATE) embeds high dimensional single-cell data into two or three dimensions for visualization of biological progressions.

For more information and access to the object-oriented interface, read the [PHATE documentation](https://phate.readthedocs.io/en/stable/index.html "(in PHATE v1.0.11)"). For tutorials, bug reports, and R/MATLAB implementations, visit the [PHATE GitHub page](https://github.com/KrishnaswamyLab/PHATE/). For help using PHATE, go [here](https://krishnaswamylab.org/get-help).

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**n_components** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)  
number of dimensions in which the data will be embedded

**k** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)  
number of nearest neighbors on which to build kernel

**a** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `15`)  
sets decay rate of kernel tails. If None, alpha decaying kernel is not used

**n_landmark** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2000`)  
number of landmarks to use in fast PHATE

**t** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'auto'`)  
power to which the diffusion operator is powered sets the level of diffusion. If ‘auto’, t is selected according to the knee point in the Von Neumann Entropy of the diffusion operator

**gamma** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1.0`)  
Informational distance constant between -1 and 1. `gamma=1` gives the PHATE log potential, `gamma=0` gives a square root potential.

**n_pca** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `100`)  
Number of principal components to use for calculating neighborhoods. For extremely large datasets, using n_pca \< 20 allows neighborhoods to be calculated in log(n_samples) time.

**knn_dist** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'euclidean'`)  
recommended values: ‘euclidean’ and ‘cosine’ Any metric from `scipy.spatial.distance` can be used distance metric for building kNN graph

**mds_dist** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'euclidean'`)  
recommended values: ‘euclidean’ and ‘cosine’ Any metric from `scipy.spatial.distance` can be used distance metric for MDS

**mds** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'classic'`, `'metric'`, `'nonmetric'`\] (default: `'metric'`)  
Selects which MDS algorithm is used for dimensionality reduction.

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The number of jobs to use for the computation. If `None`, `sc.settings.n_jobs` is used. If -1 all CPUs are used. If 1 is given, no parallel computing code is used at all, which is useful for debugging. For n_jobs below -1, (n_cpus + 1 + n_jobs) are used. Thus for n_jobs = -2, all CPUs but one are used

**random_state** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`RandomState`](https://numpy.org/doc/stable/reference/random/legacy.html#numpy.random.RandomState "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random seed. Defaults to the global `numpy` random number generator

**verbose** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True` or an [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")/[`Verbosity`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Verbosity.html#scanpy.Verbosity "scanpy.Verbosity") ≥ 2/[`hint`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Verbosity.hint.html#scanpy.Verbosity.hint "scanpy.Verbosity.hint"), print status messages. If `None`, [`scanpy.settings.verbosity`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.verbosity "scanpy.settings.verbosity") is used.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Return a copy instead of writing to `adata`.

**kwargs**  
Additional arguments to `phate.PHATE`

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Depending on `copy`, returns or updates `adata` with the following fields.

**X_phate**`np.ndarray`, (`adata.obs`, shape=\[n_samples, n_components\], dtype `float`)  
PHATE coordinates of data.

Examples

    >>> from anndata import AnnData
    >>> import scanpy.external as sce
    >>> import phate
    >>> tree_data, tree_clusters = phate.tree.gen_dla(
    ...     n_dim=100,
    ...     n_branch=20,
    ...     branch_length=100,
    ... )
    >>> tree_data.shape
    (2000, 100)
    >>> adata = AnnData(tree_data)
    >>> sce.tl.phate(adata, k=5, a=20, t=150)
    FutureWarning: The function phate is deprecated and will be removed in the future. Use the `phate <https://github.com/KrishnaswamyLab/PHATE>`_ package directly.
        sce.tl.phate(adata, k=5, a=20, t=150)
    >>> adata.obsm["X_phate"].shape
    (2000, 2)
    >>> sce.pl.phate(adata)
    FutureWarning: The function phate is deprecated and will be removed in the future. Use :func:`scanpy.pl.embedding` with ``basis='phate'`` instead.
        sce.pl.phate(adata)
