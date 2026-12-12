# scanpy.tl.marker_gene_overlap

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.marker_gene_overlap.html

scanpy.tl.marker_gene_overlap(*adata*, *reference_markers*, *\**, *key='rank_genes_groups'*, *method='overlap_count'*, *normalize=None*, *top_n_markers=None*, *adj_pval_threshold=None*, *out=True*, *key_added=None*, *inplace=None*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/tools/_marker_gene_overlap.py#L78-L301)  
Calculate an overlap score between data-derived marker genes and provided markers.

Marker gene overlap scores can be quoted as overlap counts, overlap coefficients, or jaccard indices. The method returns a pandas dataframe which can be used to annotate clusters based on marker gene overlaps.

This function was written by Malte Luecken.

Parameters:  
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)")  
The annotated data matrix.

**reference_markers** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`set`](https://docs.python.org/3/builtins/stdtypes.html#set "(in Python v3.15)")\] \| [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\]  
A marker gene dictionary object. Keys should be strings with the cell identity name and values are sets or lists of strings which match format of `adata.var_name`.

**key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'rank_genes_groups'`)  
The key in `adata.uns` where the rank_genes_groups output is stored. By default this is `'rank_genes_groups'`.

**method** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'overlap_count'`, `'overlap_coef'`, `'jaccard'`\] (default: `'overlap_count'`)  
(default: `overlap_count`) Method to calculate marker gene overlap. `'overlap_count'` uses the intersection of the gene set, `'overlap_coef'` uses the overlap coefficient, and `'jaccard'` uses the Jaccard index.

**normalize** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'reference'`, `'data'`\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Normalization option for the marker gene overlap output. This parameter can only be set when `method` is set to `'overlap_count'`. `'reference'` normalizes the data by the total number of marker genes given in the reference annotation per group. `'data'` normalizes the data by the total number of marker genes used for each cluster.

**top_n_markers** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
The number of top data-derived marker genes to use. By default the top 100 marker genes are used. If `adj_pval_threshold` is set along with `top_n_markers`, then `adj_pval_threshold` is ignored.

**adj_pval_threshold** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
A significance threshold on the adjusted p-values to select marker genes. This can only be used when adjusted p-values are calculated by `sc.tl.rank_genes_groups()`. If `adj_pval_threshold` is set along with `top_n_markers`, then `adj_pval_threshold` is ignored.

**out** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Must be [`True`](https://docs.python.org/3/builtins/constants.html#True "(in Python v3.15)") (the default): the marker gene overlap scores are returned. Writing them to [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") is not implemented.

**key_added** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Omit it, the result can only be returned.

Unused, since writing to [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "(in anndata v0.13.3.post0)") is not implemented.

**inplace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Deprecated since version 1.13.0: Omit it, the result can only be returned.

`inplace=False` is `out=True`.

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Returns:  
The marker gene overlap scores as a [`pandas.DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") (dtype `float`).

Examples

    >>> import scanpy as sc
    >>> adata = sc.datasets.pbmc68k_reduced()
    >>> sc.pp.pca(adata, svd_solver="arpack")
    >>> sc.pp.neighbors(adata)
    >>> sc.tl.leiden(adata, flavor="igraph")
    >>> sc.tl.rank_genes_groups(adata, groupby="leiden")
    >>> marker_genes = {
    ...     "CD4 T cells": {"IL7R"},
    ...     "CD14+ Monocytes": {"CD14", "LYZ"},
    ...     "B cells": {"MS4A1"},
    ...     "CD8 T cells": {"CD8A"},
    ...     "NK cells": {"GNLY", "NKG7"},
    ...     "FCGR3A+ Monocytes": {"FCGR3A", "MS4A7"},
    ...     "Dendritic Cells": {"FCER1A", "CST3"},
    ...     "Megakaryocytes": {"PPBP"},
    ... }
    >>> marker_matches = sc.tl.marker_gene_overlap(adata, marker_genes)
