# scanpy.get.pca

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.get.pca.html

scanpy.get.pca(*adata*, *\**, *use=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/get/get.py#L415-L479)  
Return PCA results as an [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") indexed by component.

The principal components (not the genes) become the variables, so per-component quantities like the variance ratio become `.var` columns. Useful for feeding into functions that expect an axis to rank over, e.g. [`ranking()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pl.ranking.html#scanpy.pl.ranking "scanpy.pl.ranking").

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
Annotated data matrix with PCA computed, e.g. via [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca").

**use** [`MultiAcc`](https://anndata.scverse.org/en/stable/generated/anndata.acc.MultiAcc.html#anndata.acc.MultiAcc "(in anndata v0.13.3.post0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Where [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca") wrote the embedding, i.e. the `out` passed to it, e.g. `A.obsm['p']` (with its `.uns` entry `'p'`). [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")s are [`resolve()`](https://anndata.scverse.org/en/stable/generated/anndata.acc.AdAcc.html#anndata.acc.AdAcc.resolve "(in anndata v0.13.3.post0)")d. If [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)"), the default places.

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
An [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") with:

`.X`  
the PCA embedding (e.g. `adata.obsm['X_pca']`), observations × components.

`.obs`  
`adata.obs`, unchanged.

`.var`  
one row per principal component (named `PC1`, `PC2`, …), with `variance` and `variance_ratio` columns taken from the `.uns` entry (e.g. `adata.uns['pca']`).

Examples

    import scanpy as sc
    sc.settings.preset = sc.Preset.ScanpyV2Preview
    adata = sc.datasets.pbmc68k_reduced()
    sc.get.pca(adata)

    AnnData object with n_obs × n_vars = 700 × 50
        obs: 'bulk_labels', 'n_genes', 'percent_mito', 'n_counts', 'S_score', 'G2M_score', 'phase', 'louvain'
        var: 'variance', 'variance_ratio'
        layers: None (.X)
