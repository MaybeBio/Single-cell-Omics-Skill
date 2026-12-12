# anndata.AnnData.chunk_X

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.chunk_X.html

AnnData.chunk_X(*select=1000*, *\**, *replace=True*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L1996-L2044)  
Return a chunk of the data matrix [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X") with random or specified indices.

Parameters:  
**select** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")\[[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\] \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")  
Depending on the type:

[`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")  
A random chunk with `select` rows will be returned.

[sequence](https://docs.python.org/3/glossary.html#term-sequence "(in Python v3.15)") (e.g. a list, tuple or numpy array) of [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")  
A chunk with these indices will be returned.

**replace** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")  
If `select` is an integer then `True` means random sampling of indices with replacement, `False` without replacement.
