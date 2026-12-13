# scvi.data.cellxgene

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.cellxgene.html

# scvi.data.cellxgene

scvi.data.cellxgene(*url*, *filename=None*, *save_path='data/'*, *return_path=False*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_datasets.py#L128-L157)
Loads a file from [cellxgene](https://cellxgene.cziscience.com/) portal.

Parameters:
**url** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
URL to cellxgene session

**filename** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
manual override of the filename to write to.

**save_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'data/'`)
Location to use when saving/loading the data.

**return_path** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Whether to return the path to the downloaded file.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

Returns:
adata initialized with cellxgene data
