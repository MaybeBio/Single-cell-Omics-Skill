# anndata.AnnData.chunked_X

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.chunked_X.html

AnnData.chunked_X(*chunk_size=None*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1972-L1994)  
Return an iterator over the rows of the data matrix [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X").

Parameters:  
**chunk_size** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")  
Row size of a single chunk.
