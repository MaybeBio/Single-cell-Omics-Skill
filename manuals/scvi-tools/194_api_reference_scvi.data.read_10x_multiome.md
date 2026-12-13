# scvi.data.read_10x_multiome

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.read_10x_multiome.html

# scvi.data.read_10x_multiome

scvi.data.read_10x_multiome(*base_path*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_read.py#L41-L71)
Read Multiome (scRNA + scATAC) data outputted by 10x Genomics software.

Parameters:
**base_path** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`Path`](https://docs.python.org/3/library/pathlib.html#pathlib.Path "(in Python v3.15)")
Path to directory with matrix, barcodes file, etc.

Return type:
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)")
