# scvi.data.purified_pbmc_dataset

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.purified_pbmc_dataset.html

# scvi.data.purified_pbmc_dataset

scvi.data.purified_pbmc_dataset(*save_path='data/'*, *subset_datasets=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L191-L221)
Purified PBMC dataset.

From: “Massively parallel digital transcriptional profiling of single cells”.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

**subset_datasets** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
index for subsetting the following list of datasets which are used to form the `PurifiedPBMCDataset`: “cd4_t_helper”, “regulatory_t”, “naive_t”, “memory_t”, “cytotoxic_t”, “naive_cytotoxic”, “b_cells”, “cd34”, “cd56_nk”, “cd14_monocytes”.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`) and label info (`.obs['labels']`)

Examples

    >>> import scvi
    >>> adata = scvi.data.purified_pbmc_dataset()
