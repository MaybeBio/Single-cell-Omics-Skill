# scvi.data.breast_cancer_dataset

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.breast_cancer_dataset.html

# scvi.data.breast_cancer_dataset

scvi.data.breast_cancer_dataset(*save_path='data/'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L339-L356)
Loads breast cancer dataset.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`) and label info (`.obs['labels']`)

Examples

    >>> import scvi
    >>> adata = scvi.data.breast_cancer_dataset()
