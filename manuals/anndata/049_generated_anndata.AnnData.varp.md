# anndata.AnnData.varp

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.varp.html

property AnnData.varp: [PairwiseArrays](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") \| [PairwiseArraysView](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L955-L965)  
Pairwise annotation of variables/features, a mutable mapping with array-like values.

Stores for each key a two or higher-dimensional [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") whose first two dimensions are of length `n_var`. Is sliced with `data` and `var` but behaves otherwise like a [mapping](https://docs.python.org/3/glossary.html#term-mapping "(in Python v3.15)").
