# scvi.data.cortex

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.cortex.html

# scvi.data.cortex

scvi.data.cortex(*save_path='data/'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L479-L501)
Loads cortex dataset.

The [Mouse Cortex Cells dataset](https://storage.googleapis.com/linnarsson-lab-www-blobs/blobs/cortex/expression_mRNA_17-Aug-2014.txt) contains 3005 mouse cortex cells and gold-standard labels for seven distinct cell types. Each cell type corresponds to a cluster to recover.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`) and label info (`.obs['labels']`)

Examples

    >>> import scvi
    >>> adata = scvi.data.cortex()
