# scanpy.external.tl.trimap

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.tl.trimap.html

scanpy.external.tl.trimap(*adata*, *n_components=2*, *\**, *n_inliers=10*, *n_outliers=5*, *n_random=5*, *metric='euclidean'*, *weight_adj=500.0*, *lr=1000.0*, *n_iters=400*, *verbose=None*, *copy=False*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/tl/_trimap.py#L21-L146)  
TriMap: Large-scale Dimensionality Reduction Using Triplets \[[Amid and Warmuth, 2019](https://scanpy.scverse.org/en/stable/references.html#id2 "Ehsan Amid and Manfred K. Warmuth. Trimap: large-scale dimensionality reduction using triplets. 2019. URL: https://arxiv.org/abs/1910.00204, doi:10.48550/ARXIV.1910.00204.")\].

Deprecated: The function trimap is deprecated and will be removed in the future. Use the \`trimap \<https://github.com/eamid/trimap\>\`\_ package directly, or its \`JAX implementation \<https://github.com/google-research/google-research/tree/master/trimap\>\`\_.

Deprecated since version 1.13.0: Use the [trimap](https://github.com/eamid/trimap) package directly, or its [JAX implementation](https://github.com/google-research/google-research/tree/master/trimap).

TriMap is a dimensionality reduction method that uses triplet constraints to form a low-dimensional embedding of a set of points. The triplet constraints are of the form “point i is closer to point j than point k”. The triplets are sampled from the high-dimensional representation of the points and a weighting scheme is used to reflect the importance of each triplet.

TriMap provides a significantly better global view of the data than the other dimensionality reduction methods such t-SNE, LargeVis, and UMAP. The global structure includes relative distances of the clusters, multiple scales in the data, and the existence of possible outliers. We define a global score to quantify the quality of an embedding in reflecting the global structure of the data.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix.

**n_components** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `2`)  
Number of dimensions of the embedding.

**n_inliers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)  
Number of inlier points for triplet constraints.

**n_outliers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)  
Number of outlier points for triplet constraints.

**n_random** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5`)  
Number of random triplet constraints per point.

**metric** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'angular'`, `'euclidean'`, `'hamming'`, `'manhattan'`\] (default: `'euclidean'`)  
Distance measure: ‘angular’, ‘euclidean’, ‘hamming’, ‘manhattan’.

**weight_adj** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `500.0`)  
Adjusting the weights using a non-linear transformation.

**lr** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `1000.0`)  
Learning rate.

**n_iters** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `400`)  
Number of iterations.

**verbose** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
If `True`, print the progress report. If `None`, `sc.settings.verbosity` is used.

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)  
Return a copy instead of writing to `adata`.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Depending on `copy`, returns or updates `adata` with the following fields.

**X_trimap**[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)"), ([`obsm`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsm.html#anndata.AnnData.obsm "(in anndata v0.13.3.post0)"), shape=(n_samples, n_components), dtype `float`)  
TriMap coordinates of data.

Example

    >>> import scanpy as sc
    >>> import scanpy.external as sce
    >>> pbmc = sc.datasets.pbmc68k_reduced()
    >>> pbmc = sce.tl.trimap(pbmc, copy=True)
    FutureWarning: The function trimap is deprecated and will be removed in the future. Use the `trimap <https://github.com/eamid/trimap>`_ package directly, or its `JAX implementation <https://github.com/google-research/google-research/tree/master/trimap>`_.
        pbmc = sce.tl.trimap(pbmc, copy=True)
    >>> sce.pl.trimap(pbmc, color=["bulk_labels"], s=10)
    FutureWarning: The function trimap is deprecated and will be removed in the future. Use :func:`scanpy.pl.embedding` with ``basis='trimap'`` instead.
        sce.pl.trimap(pbmc, color=["bulk_labels"], s=10)
