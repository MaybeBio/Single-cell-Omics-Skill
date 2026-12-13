# scvi.data.organize_multiome_anndatas

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.organize_multiome_anndatas.html

# scvi.data.organize_multiome_anndatas

scvi.data.organize_multiome_anndatas(*multi_anndata*, *rna_anndata=None*, *atac_anndata=None*, *modality_key='modality'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_preprocessing.py#L297-L362)
Concatenate multiome and single-modality input anndata objects.

These anndata objects should already have been preprocessed so that both single-modality objects use a subset of the features used in the multiome object. The feature names (index of `.var`) should match between the objects.

Parameters:
**multi_anndata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
AnnData object with Multiome data (Gene Expression and Chromatin Accessibility)

**rna_anndata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with gene expression data

**atac_anndata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
AnnData object with chromatin accessibility data

**modality_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'modality'`)
The key to add to the resulting AnnData `.obs`, indicating the modality each cell originated from. Default is “modality”.

Notes

Features that exist in either rna_anndata or atac_anndata but do not exist in multi_anndata will be discarded.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
An AnnData object with all cells in the input objects
