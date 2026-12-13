# scvi.data.pbmcs_10x_cite_seq

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.pbmcs_10x_cite_seq.html

# scvi.data.pbmcs_10x_cite_seq

scvi.data.pbmcs_10x_cite_seq(*save_path='data/'*, *protein_join='inner'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L359-L391)
Filtered PBMCs from 10x Genomics profiled with RNA and protein.

Datasets were filtered for doublets and other outliers as in [YosefLab/totalVI_reproducibility](https://github.com/YosefLab/totalVI_reproducibility/blob/master/data/data_filtering_scripts/pbmc_10k/pbmc_10k.py)

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

**protein_join** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'inner'`)
Whether to take an inner join or outer join of proteins

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`), and protein expression (`.obsm["protein_expression"]`)

Missing protein values are zero, when `protein_join == "outer` and are identified during `AnnData` setup.

Examples

    >>> import scvi
    >>> adata = scvi.data.pbmcs_10x_cite_seq()
