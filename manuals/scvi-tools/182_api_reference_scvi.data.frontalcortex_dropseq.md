# scvi.data.frontalcortex_dropseq

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.frontalcortex_dropseq.html

# scvi.data.frontalcortex_dropseq

scvi.data.frontalcortex_dropseq(*save_path='data/'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L248-L270)
Load the cells from the mouse frontal cortex (Saunders et al., 2018).

Load the 71639 annotated cells located in the frontal cortex of adult mice among the 690,000 cells studied by (Saunders et al., 2018) using the Drop-seq method. We have a 71639\*7611 gene expression matrix Among the 7611 genes, we offer the user to provide a list of genes to subsample from. If not provided, all genes are kept.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`) and label info (`.obs['labels']`)

Examples

    >>> import scvi
    >>> adata = scvi.data.frontalcortex_dropseq()
