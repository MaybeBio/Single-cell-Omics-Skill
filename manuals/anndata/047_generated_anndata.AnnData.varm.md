# anndata.AnnData.varm

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.varm.html

property AnnData.varm: [AxisArrays](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") \| [AxisArraysView](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L931-L941)  
Multi-dimensional annotation of variables/features (mutable structured [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")).

Stores for each key a two or higher-dimensional [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") of length `n_vars`. Is sliced with `data` and `var` but behaves otherwise like a [mapping](https://docs.python.org/3/glossary.html#term-mapping "(in Python v3.15)").
