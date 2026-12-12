# scanpy.external.pp.magic

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.pp.magic.html

scanpy.external.pp.magic(*adata*, *name_list=None*, *\**, *knn=5*, *decay=1*, *knn_max=None*, *t=3*, *n_pca=100*, *solver='exact'*, *knn_dist='euclidean'*, *random_state=None*, *n_jobs=None*, *verbose=False*, *copy=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/pp/_magic.py#L27-L224)  
Markov Affinity-based Graph Imputation of Cells (MAGIC) API \[[van Dijk *et al.*, 2018](https://scanpy.scverse.org/en/stable/references.html#id84 "David van Dijk, Roshan Sharma, Juozas Nainys, Kristina Yim, Pooja Kathail, Ambrose J. Carr, Cassandra Burdziak, Kevin R. Moon, Christine L. Chaffer, Diwakar Pattabiraman, Brian Bierie, Linas Mazutis, Guy Wolf, Smita Krishnaswamy, and Dana Pe’er. Recovering gene interactions from single-cell data using data diffusion. Cell, 174(3):716–729.e27, jul 2018. URL: https://doi.org/10.1016/j.cell.2018.05.061, doi:10.1016/j.cell.2018.05.061.")\].

Deprecated: The function magic is deprecated and will be removed in the future. Use :func:\`palantir.utils.run_magic_imputation\` from MAGIC’s successor \`palantir \<https://github.com/dpeerlab/Palantir\>\`\_ instead.

Deprecated since version 1.13.0: Use [`palantir.utils.run_magic_imputation()`](https://palantir.readthedocs.io/en/stable/utils.html#palantir.utils.run_magic_imputation "(in Palantir)") from MAGIC’s successor [palantir](https://github.com/dpeerlab/Palantir) instead.

MAGIC is an algorithm for denoising and transcript recover of single cells applied to single-cell sequencing data. MAGIC builds a graph from the data and uses diffusion to smooth out noise and recover the data manifold.

The algorithm implemented here has changed primarily in two ways compared to the algorithm described in van Dijk *et al.* \[[2018](https://scanpy.scverse.org/en/stable/references.html#id84 "David van Dijk, Roshan Sharma, Juozas Nainys, Kristina Yim, Pooja Kathail, Ambrose J. Carr, Cassandra Burdziak, Kevin R. Moon, Christine L. Chaffer, Diwakar Pattabiraman, Brian Bierie, Linas Mazutis, Guy Wolf, Smita Krishnaswamy, and Dana Pe’er. Recovering gene interactions from single-cell data using data diffusion. Cell, 174(3):716–729.e27, jul 2018. URL: https://doi.org/10.1016/j.cell.2018.05.061, doi:10.1016/j.cell.2018.05.061.")\]. Firstly, we use the adaptive kernel described in Moon *et al.* \[[2019](https://scanpy.scverse.org/en/stable/references.html#id47 "Kevin R. Moon, David van Dijk, Zheng Wang, Scott Gigante, Daniel B. Burkhardt, William S. Chen, Kristina Yim, Antonia van den Elzen, Matthew J. Hirn, Ronald R. Coifman, Natalia B. Ivanova, Guy Wolf, and Smita Krishnaswamy. Visualizing structure and transitions in high-dimensional biological data. Nature Biotechnology, 37(12):1482–1492, dec 2019. URL: https://doi.org/10.1038/s41587-019-0336-3, doi:10.1038/s41587-019-0336-3.")\] for improved stability. Secondly, data diffusion is applied in the PCA space, rather than the data space, for speed and memory improvements.

More information and bug reports [here](https://github.com/KrishnaswamyLab/MAGIC). For help, visit \<<https://krishnaswamylab.org/get-help>\>.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
An anndata file with `.raw` attribute representing raw counts.

**name_list** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'all_genes'`, `'pca_only'`\] \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Denoised genes to return. The default `'all_genes'`/`None` may require a large amount of memory if the input data is sparse. Another possibility is `'pca_only'`.

**knn** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)  
number of nearest neighbors on which to build kernel.

**decay** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `1`)  
sets decay rate of kernel tails. If None, alpha decaying kernel is not used.

**knn_max** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
maximum number of nearest neighbors with nonzero connection. If `None`, will be set to 3 \* `knn`.

**t** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'auto'`\] \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `3`)  
power to which the diffusion operator is powered. This sets the level of diffusion. If ‘auto’, t is selected according to the Procrustes disparity of the diffused data.

**n_pca** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `100`)  
Number of principal components to use for calculating neighborhoods. For extremely large datasets, using n_pca \< 20 allows neighborhoods to be calculated in roughly log(n_samples) time. If `None`, no PCA is performed.

**solver** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'exact'`, `'approximate'`\] (default: `'exact'`)  
Which solver to use. “exact” uses the implementation described in van Dijk *et al.* \[[2018](https://scanpy.scverse.org/en/stable/references.html#id84 "David van Dijk, Roshan Sharma, Juozas Nainys, Kristina Yim, Pooja Kathail, Ambrose J. Carr, Cassandra Burdziak, Kevin R. Moon, Christine L. Chaffer, Diwakar Pattabiraman, Brian Bierie, Linas Mazutis, Guy Wolf, Smita Krishnaswamy, and Dana Pe’er. Recovering gene interactions from single-cell data using data diffusion. Cell, 174(3):716–729.e27, jul 2018. URL: https://doi.org/10.1016/j.cell.2018.05.061, doi:10.1016/j.cell.2018.05.061.")\]. “approximate” uses a faster implementation that performs imputation in the PCA space and then projects back to the gene space. Note, the “approximate” solver may return negative values.

**knn_dist** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'euclidean'`)  
recommended values: ‘euclidean’, ‘cosine’, ‘precomputed’ Any metric from `scipy.spatial.distance` can be used distance metric for building kNN graph. If ‘precomputed’, `data` should be an n_samples x n_samples distance or affinity matrix.

**random_state** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`RandomState`](https://numpy.org/doc/stable/reference/random/legacy.html#numpy.random.RandomState "(in NumPy v2.5)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Random seed. Defaults to the global `numpy` random number generator.

**n_jobs** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Number of threads to use in training. All cores are used by default.

**verbose** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
If `True` or an integer `>= 2`, print status messages. If `None`, `sc.settings.verbosity` is used.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If true, a copy of anndata is returned. If `None`, `copy` is True if `genes` is not `'all_genes'` or `'pca_only'`. `copy` may only be False if `genes` is `'all_genes'` or `'pca_only'`, as the resultant data will otherwise have different column names from the input data.

**kwargs**  
Additional arguments to `magic.MAGIC`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
If `copy` is True, AnnData object is returned.

If `subset_genes` is not `all_genes`, PCA on MAGIC values of cells are stored in `adata.obsm['X_magic']` and `adata.X` is not modified.

The raw counts are stored in `.raw` attribute of AnnData object.

Examples

    >>> import scanpy as sc
    >>> import scanpy.external as sce
    >>> adata = sc.datasets.paul15()
    >>> sc.pp.normalize_total(adata)
    >>> sc.pp.sqrt(adata)  # or sc.pp.log1p(adata)
    >>> adata_magic = sce.pp.magic(adata, name_list=["Mpo", "Klf1", "Ifitm1"], knn=5)
    FutureWarning: The function magic is deprecated and will be removed in the future. Use :func:`palantir.utils.run_magic_imputation` from MAGIC’s successor `palantir <https://github.com/dpeerlab/Palantir>`_ instead.
        adata_magic = sce.pp.magic(adata, name_list=["Mpo", "Klf1", "Ifitm1"], knn=5)
    >>> adata_magic.shape
    (2730, 3)
    >>> sce.pp.magic(adata, name_list="pca_only", knn=5)
    FutureWarning: The function magic is deprecated and will be removed in the future. Use :func:`palantir.utils.run_magic_imputation` from MAGIC’s successor `palantir <https://github.com/dpeerlab/Palantir>`_ instead.
        sce.pp.magic(adata, name_list="pca_only", knn=5)
    >>> adata.obsm["X_magic"].shape
    (2730, 100)
    >>> sce.pp.magic(adata, name_list="all_genes", knn=5)
    FutureWarning: The function magic is deprecated and will be removed in the future. Use :func:`palantir.utils.run_magic_imputation` from MAGIC’s successor `palantir <https://github.com/dpeerlab/Palantir>`_ instead.
        sce.pp.magic(adata, name_list="all_genes", knn=5)
    >>> adata.X.shape
    (2730, 3451)
