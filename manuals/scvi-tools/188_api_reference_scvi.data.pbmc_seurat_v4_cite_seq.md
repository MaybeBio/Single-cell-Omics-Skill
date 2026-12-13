# scvi.data.pbmc_seurat_v4_cite_seq

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.pbmc_seurat_v4_cite_seq.html

# scvi.data.pbmc_seurat_v4_cite_seq

scvi.data.pbmc_seurat_v4_cite_seq(*save_path='data/'*, *apply_filters=True*, *aggregate_proteins=True*, *mask_protein_batches=0*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L641-L698)
Dataset of PBMCs measured with CITE-seq (161764 cells).

This dataset was first presented in the Seurat v4 paper:

<https://doi.org/10.1016/j.cell.2021.04.048>

It contains 8 volunteers in an HIV vaccine trial measured at 3 time points; thus, there are 24 batches in this dataset.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

**apply_filters** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Apply filters at cell and protein level. At the cell level, this filters on protein library size, number of proteins detected, percent mito, and removes cells labeled as doublets.

**aggregate_proteins** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Antibodies targeting the same surface protein are added together, and isotype controls are removed. See the source code for full details.

**mask_protein_batches** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `0`)
Set proteins in these many batches to be all zero (considered missing for [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI").). This improves transfer learning with this dataset.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData

Notes

This is not the same exact dataset as can be downloaded from:

<https://satijalab.org/seurat/articles/multimodal_reference_mapping.html>

This is due to the fact that the object linked in the tutorial above does not contain the actual UMI count data for RNA. UMI counts had to be separately downloaded from GEO (GSE164378). The counts in that object are an output of the scTransform method and should not be treated like UMI counts.

Examples

    >>> import scvi
    >>> adata = scvi.data.pbmc_seurat_v4_cite_seq()
