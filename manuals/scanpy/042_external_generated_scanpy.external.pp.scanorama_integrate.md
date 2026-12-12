# scanpy.external.pp.scanorama_integrate

> Source: https://scanpy.scverse.org/en/stable/external/generated/scanpy.external.pp.scanorama_integrate.html

scanpy.external.pp.scanorama_integrate(*adata*, *key*, *\**, *basis='X_pca'*, *adjusted_basis='X_scanorama'*, *knn=20*, *sigma=15*, *approx=True*, *alpha=0.1*, *batch_size=5000*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/external/pp/_scanorama_integrate.py#L16-L153)  
Use Scanorama \[[Hie *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id27 "Brian Hie, Bryan Bryson, and Bonnie Berger. Efficient integration of heterogeneous single-cell transcriptomes using scanorama. Nature Biotechnology, 37(6):685–691, may 2019. URL: https://doi.org/10.1038/s41587-019-0113-3, doi:10.1038/s41587-019-0113-3.")\] to integrate different experiments.

Deprecated: The function scanorama_integrate is deprecated and will be removed in the future. Use \`snapatac2.pp.scanorama_integrate \<https://scverse.org/SnapATAC2/api/\_autosummary/snapatac2.pp.scanorama_integrate.html\>\`\_ instead.

Deprecated since version 1.13.0: Use [snapatac2.pp.scanorama_integrate](https://scverse.org/SnapATAC2/api/_autosummary/snapatac2.pp.scanorama_integrate.html) instead.

Scanorama \[[Hie *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id27 "Brian Hie, Bryan Bryson, and Bonnie Berger. Efficient integration of heterogeneous single-cell transcriptomes using scanorama. Nature Biotechnology, 37(6):685–691, may 2019. URL: https://doi.org/10.1038/s41587-019-0113-3, doi:10.1038/s41587-019-0113-3.")\] is an algorithm for integrating single-cell data from multiple experiments stored in an AnnData object. This function should be run after performing PCA but before computing the neighbor graph, as illustrated in the example below.

This uses the implementation of [scanorama](https://github.com/brianhie/scanorama) \[[Hie *et al.*, 2019](https://scanpy.scverse.org/en/stable/references.html#id27 "Brian Hie, Bryan Bryson, and Bonnie Berger. Efficient integration of heterogeneous single-cell transcriptomes using scanorama. Nature Biotechnology, 37(6):685–691, may 2019. URL: https://doi.org/10.1038/s41587-019-0113-3, doi:10.1038/s41587-019-0113-3.")\].

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
The name of the column in `adata.obs` that differentiates among experiments/batches. Cells from the same batch must be contiguously stored in `adata`.

**basis** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'X_pca'`)  
The name of the field in `adata.obsm` where the PCA table is stored. Defaults to `'X_pca'`, which is the default for `sc.pp.pca()`.

**adjusted_basis** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'X_scanorama'`)  
The name of the field in `adata.obsm` where the integrated embeddings will be stored after running this function. Defaults to `X_scanorama`.

**knn** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `20`)  
Number of nearest neighbors to use for matching.

**sigma** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `15`)  
Correction smoothing parameter on Gaussian kernel.

**approx** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Use approximate nearest neighbors with Python `annoy`; greatly speeds up matching runtime.

**alpha** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)  
Alignment score minimum cutoff.

**batch_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `5000`)  
The batch size used in the alignment vector computation. Useful when integrating very large (\>100k samples) datasets. Set to large value that runs within available memory.

**kwargs**  
Any additional arguments will be passed to `scanorama.assemble()`.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:  
Updates adata with the field `adata.obsm[adjusted_basis]`, containing Scanorama embeddings such that different experiments are integrated.

Example

First, load libraries and example dataset, and preprocess.

    >>> import scanpy as sc
    >>> import scanpy.external as sce
    >>> adata = sc.datasets.pbmc3k()
    >>> sc.pp.recipe_zheng17(adata)
    >>> sc.pp.pca(adata)

We now arbitrarily assign a batch metadata variable to each cell for the sake of example, but during real usage there would already be a column in `adata.obs` giving the experiment each cell came from.

    >>> adata.obs["batch"] = 1350 * ["a"] + 1350 * ["b"]

Finally, run Scanorama. Afterwards, there will be a new table in `adata.obsm` containing the Scanorama embeddings.

    >>> sce.pp.scanorama_integrate(adata, "batch", verbose=1)
    FutureWarning: The function scanorama_integrate is deprecated and will be removed in the future. Use `snapatac2.pp.scanorama_integrate <https://scverse.org/SnapATAC2/api/_autosummary/snapatac2.pp.scanorama_integrate.html>`_ instead.
        sce.pp.scanorama_integrate(adata, "batch", verbose=1)
    Processing datasets a <=> b
    >>> "X_scanorama" in adata.obsm
    True
