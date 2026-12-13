# scvi.data.organize_cite_seq_10x

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.organize_cite_seq_10x.html

# scvi.data.organize_cite_seq_10x

scvi.data.organize_cite_seq_10x(*adata*, *copy=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_preprocessing.py#L253-L294)
Organize anndata object loaded from 10x for scvi models.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object with RNA and protein data in `.X`

**copy** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to copy the anndata object

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
If copy is True, returns anndata object organized for input to scvi models

Else, updates the anndata inplace

Examples

    >>> adata = scanpy.read_10x_h5(<path_to_10x_h5_file>, gex_only=False)
    >>> adata
    AnnData object with n_obs × n_vars = 713 × 33555
        var: 'gene_ids', 'feature_types', 'genome'
    >>> organize_cite_seq_10x(adata)
    >>> adata
    AnnData object with n_obs × n_vars = 713 × 33538
        var: 'gene_ids', 'feature_types', 'genome'
        obsm: 'protein_expression'
