# anndata.experimental.AnnCollection.obsm

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.AnnCollection.obsm.html

property AnnCollection.obsm: [AxisArrays](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/multi_files/_anncollection.py#L893-L901)  
Multi-dimensional annotation of observations.

If `join_obsm` was set to “inner”, subset objects’ `.obsm` will point to this `.obsm`; otherwise, to `.obsm` of the underlying objects (`adatas`). In the latter case, `.obsm` of this object will be `None`.
