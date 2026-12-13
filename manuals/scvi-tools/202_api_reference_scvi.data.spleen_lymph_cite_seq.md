# scvi.data.spleen_lymph_cite_seq

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.spleen_lymph_cite_seq.html

# scvi.data.spleen_lymph_cite_seq

scvi.data.spleen_lymph_cite_seq(*save_path='data/'*, *protein_join='inner'*, *remove_outliers=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L394-L429)
Immune cells from the murine spleen and lymph nodes \[[Gayoso *et al.*, 2021](https://docs.scvi-tools.org/en/stable/references.html#id20 "Adam Gayoso, Zoë Steier, Romain Lopez, Jeffrey Regier, Kristopher L. Nazor, Aaron Streets, and Nir Yosef. Joint probabilistic modeling of single-cell multi-omic data with totalVI. Nature Methods, 18(3):272–282, February 2021. doi:10.1038/s41592-020-01050-x.")\].

This dataset was used throughout the totalVI manuscript and named SLN-all.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

**protein_join** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'inner'`)
Whether to take an inner join or outer join of proteins

**remove_outliers** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to remove clusters annotated as doublet or low quality

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`), label info (`.obs['cell_types']`),
protein expression (`.obsm["protein_expression"]`), and tissue (`.obs['tissue']`).

Missing protein values are zero, when `protein_join == "outer` and are identified during `AnnData` setup.

Examples

    >>> import scvi
    >>> adata = scvi.data.spleen_lymph_cite_seq()
