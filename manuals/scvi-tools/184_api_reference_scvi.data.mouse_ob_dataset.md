# scvi.data.mouse_ob_dataset

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.mouse_ob_dataset.html

# scvi.data.mouse_ob_dataset

scvi.data.mouse_ob_dataset(*save_path='data/'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L319-L336)
Loads mouse ob dataset.

Parameters:
**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")

Returns:
AnnData with batch info (`.obs['batch']`) and label info (`.obs['labels']`)

Examples

    >>> import scvi
    >>> adata = scvi.data.mouse_ob_dataset()
