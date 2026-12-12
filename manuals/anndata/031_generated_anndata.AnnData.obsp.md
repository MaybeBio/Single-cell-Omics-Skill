# anndata.AnnData.obsp

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.obsp.html

property AnnData.obsp: [PairwiseArrays](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") \| [PairwiseArraysView](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L943-L953)  
Pairwise annotation of observations, a mutable mapping with array-like values.

Stores for each key a two or higher-dimensional [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") whose first two dimensions are of length `n_obs`. Is sliced with `data` and `obs` but behaves otherwise like a [mapping](https://docs.python.org/3/glossary.html#term-mapping "(in Python v3.15)").
