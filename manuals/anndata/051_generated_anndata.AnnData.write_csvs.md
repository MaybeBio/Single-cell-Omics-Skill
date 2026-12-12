# anndata.AnnData.write_csvs

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.write_csvs.html

AnnData.write_csvs(*dirname*, *\**, *skip_data=True*, *sep=','*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1870-L1891)  
Write annotation to `.csv` files.

It is not possible to recover the full [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "anndata.AnnData") from these files. Use [`write()`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.write.html#anndata.AnnData.write "anndata.AnnData.write") for this.

Parameters:  
**dirname** [`PathLike`](https://docs.python.org/3/library/os.html#os.PathLike "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\] \| [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Name of directory to which to export.

**skip_data** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
Skip the data matrix [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X").

**sep** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")  
Separator for the data.
