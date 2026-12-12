# scanpy.datasets.pbmc3k_processed

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.datasets.pbmc3k_processed.html

scanpy.datasets.pbmc3k_processed()[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/datasets/_datasets.py#L486-L523)  
Processed 3k PBMCs from 10x Genomics.

Processed using the basic tutorial [Preprocessing and clustering 3k PBMCs (legacy workflow)](https://scanpy.scverse.org/en/stable/tutorials/basics/clustering-2017.html).

For preprocessing, cells are filtered out that have few gene counts or too high a `percent_mito`. The counts are logarithmized and only genes marked by [`highly_variable_genes()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.highly_variable_genes.html#scanpy.pp.highly_variable_genes "scanpy.pp.highly_variable_genes") are retained. The [`obs`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obs.html#anndata.AnnData.obs "(in anndata v0.13.3.post0)") variables `n_counts` and `percent_mito` are corrected for using [`regress_out()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.regress_out.html#scanpy.pp.regress_out "scanpy.pp.regress_out"), and values are scaled and clipped by [`scale()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.scale.html#scanpy.pp.scale "scanpy.pp.scale"). Finally, [`pca()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.pca.html#scanpy.pp.pca "scanpy.pp.pca") and [`neighbors()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.pp.neighbors.html#scanpy.pp.neighbors "scanpy.pp.neighbors") are calculated.

As analysis steps, the embeddings [`tsne()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.tsne.html#scanpy.tl.tsne "scanpy.tl.tsne") and [`umap()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.umap.html#scanpy.tl.umap "scanpy.tl.umap") are performed. Communities are identified using [`louvain()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.louvain.html#scanpy.tl.louvain "scanpy.tl.louvain") and marker genes using [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "scanpy.tl.rank_genes_groups").

Return type:  
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")

Returns:  
Annotated data matrix.

Examples

    >>> import scanpy as sc
    >>> sc.datasets.pbmc3k_processed()
    AnnData object with n_obs × n_vars = 2638 × 1838
        obs: 'n_genes', 'percent_mito', 'n_counts', 'louvain'
        var: 'n_cells'
        uns: 'draw_graph', 'louvain', 'louvain_colors', 'neighbors', 'pca', 'rank_genes_groups'
        obsm: 'X_pca', 'X_tsne', 'X_umap', 'X_draw_graph_fr'
        varm: 'PCs'
        obsp: 'distances', 'connectivities'
        layers: None (.X)
